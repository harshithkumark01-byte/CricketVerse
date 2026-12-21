"""Local SQLite user account store with salted PBKDF2 password hashing."""

from dataclasses import dataclass
from datetime import datetime, timezone
from email.message import EmailMessage
import hashlib
import hmac
import html
import json
import os
from pathlib import Path
import re
import smtplib
import sqlite3
import subprocess
import threading
from typing import Any, Dict, List, Optional, Tuple
import requests

DEFAULT_DB_PATH = Path(__file__).resolve().parent.parent.parent / "data" / "users.db"
DEFAULT_LOG_PATH = Path(__file__).resolve().parent.parent.parent / "data" / "signups_log.txt"
_EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


@dataclass
class UserAccount:
    user_id: int
    name: str
    email: str
    preferred_tournament: Optional[str] = None
    created_at: str = ""


@dataclass
class SignupRecord:
    user_id: int
    name: str
    email: str
    created_at: str

    @property
    def notification_message(self) -> str:
        ts = self.created_at[:19].replace("T", " ")
        return f"New user signed up: {self.name} ({self.email}) at {ts} UTC"


def _connect(db_path: Optional[Path] = None) -> sqlite3.Connection:
    target = Path(db_path) if db_path else DEFAULT_DB_PATH
    target.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(target))
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            password_hash TEXT NOT NULL,
            salt TEXT NOT NULL,
            preferred_tournament TEXT,
            created_at TEXT NOT NULL
        )
        """
    )
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS user_preferences (
            email TEXT PRIMARY KEY,
            fav_teams TEXT NOT NULL DEFAULT '[]',
            fav_players TEXT NOT NULL DEFAULT '[]',
            saved_matches TEXT NOT NULL DEFAULT '[]',
            reminders TEXT NOT NULL DEFAULT '[]',
            theme TEXT NOT NULL DEFAULT 'Dark',
            notify_wickets INTEGER NOT NULL DEFAULT 1,
            notify_innings INTEGER NOT NULL DEFAULT 1,
            notify_results INTEGER NOT NULL DEFAULT 1
        )
        """
    )
    conn.commit()
    return conn


def _hash_password(password: str, salt_hex: str) -> str:
    dk = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        bytes.fromhex(salt_hex),
        100_000,
    )
    return dk.hex()


def _send_windows_toast(title: str, body: str) -> None:
    """Show a non-blocking Windows desktop toast notification when a user signs up."""
    if os.name != "nt":
        return
    t_esc = html.escape(title)
    b_esc = html.escape(body)
    xml_payload = f"<toast><visual><binding template=\"ToastText02\"><text id=\"1\">{t_esc}</text><text id=\"2\">{b_esc}</text></binding></visual></toast>"
    ps_script = (
        "[Windows.UI.Notifications.ToastNotificationManager, Windows.UI.Notifications, ContentType = WindowsRuntime] | Out-Null; "
        "[Windows.Data.Xml.Dom.XmlDocument, Windows.Data.Xml.Dom.XmlDocument, ContentType = WindowsRuntime] | Out-Null; "
        "$xml = New-Object Windows.Data.Xml.Dom.XmlDocument; "
        f"$xml.LoadXml('{xml_payload}'); "
        "$toast = [Windows.UI.Notifications.ToastNotification]::new($xml); "
        "[Windows.UI.Notifications.ToastNotificationManager]::CreateToastNotifier('Microsoft.WindowsTerminal_8wekyb3d8bbwe!App').Show($toast)"
    )

    def _run() -> None:
        try:
            subprocess.run(
                ["powershell", "-NoProfile", "-WindowStyle", "Hidden", "-Command", ps_script],
                capture_output=True,
                timeout=6,
            )
        except Exception:
            pass

    threading.Thread(target=_run, daemon=True).start()


def _send_smtp_signup_email(subject: str, body: str) -> None:
    """Send an optional email notification to OWNER_EMAIL if SMTP settings are configured."""
    host = (os.getenv("SMTP_HOST") or "").strip()
    user = (os.getenv("SMTP_USER") or "").strip()
    pwd = (os.getenv("SMTP_PASS") or "").strip()
    to_addr = (os.getenv("OWNER_EMAIL") or user).strip()
    port = int(os.getenv("SMTP_PORT") or 587)
    if not (host and user and pwd and to_addr):
        return

    def _send() -> None:
        try:
            em = EmailMessage()
            em["Subject"] = subject
            em["From"] = user
            em["To"] = to_addr
            em.set_content(body)
            with smtplib.SMTP(host, port, timeout=6) as server:
                server.starttls()
                server.login(user, pwd)
                server.send_message(em)
        except Exception:
            pass

    threading.Thread(target=_send, daemon=True).start()


def _notify_signup(name: str, email: str, timestamp: str, log_path: Optional[Path] = None) -> None:
    """Log sign-up, print owner console alert, trigger Windows toast, and optional webhook/email."""
    msg = f"[{timestamp[:19].replace('T', ' ')} UTC] NEW SIGN-UP: {name} ({email})"
    target_log = Path(log_path) if log_path else DEFAULT_LOG_PATH
    target_log.parent.mkdir(parents=True, exist_ok=True)
    with target_log.open("a", encoding="utf-8") as fh:
        fh.write(msg + "\n")

    # Skip side-effect notifications during isolated temp-file unit tests
    if log_path is not None:
        return

    print(f"\n[OWNER ALERT] {msg}\n", flush=True)
    _send_windows_toast("CRICKETVERSE — New User Sign-Up", f"{name} ({email}) just signed up!")
    _send_smtp_signup_email("CRICKETVERSE New User Sign-Up", msg)

    webhook_url = (os.getenv("SIGNUP_WEBHOOK_URL") or "").strip()
    if webhook_url:
        try:
            requests.post(webhook_url, json={"text": msg, "content": msg}, timeout=4)
        except Exception:
            pass


def create_user(
    name: str,
    email: str,
    password: str,
    db_path: Optional[Path] = None,
    log_path: Optional[Path] = None,
) -> Tuple[bool, str]:
    """Register a new user account and record a sign-up notification. Returns (success, message)."""
    clean_name = (name or "").strip()
    clean_email = (email or "").strip().lower()
    if len(clean_name) < 2:
        return False, "Please enter your name (at least 2 characters)."
    if not _EMAIL_RE.match(clean_email):
        return False, "Please enter a valid email address."
    if len(password or "") < 6:
        return False, "Password must be at least 6 characters long."

    salt_hex = os.urandom(16).hex()
    pw_hash = _hash_password(password, salt_hex)
    now = datetime.now(timezone.utc).isoformat()

    conn = _connect(db_path)
    try:
        conn.execute(
            "INSERT INTO users (name, email, password_hash, salt, created_at) VALUES (?, ?, ?, ?, ?)",
            (clean_name, clean_email, pw_hash, salt_hex, now),
        )
        conn.commit()
    except sqlite3.IntegrityError:
        return False, "An account with this email already exists."
    finally:
        conn.close()

    if db_path is None or log_path is not None:
        _notify_signup(clean_name, clean_email, now, log_path=log_path)
    return True, f"Account created for {clean_name}! You can now sign in."


def authenticate_user(
    email: str,
    password: str,
    db_path: Optional[Path] = None,
) -> Tuple[Optional[UserAccount], str]:
    """Verify credentials and return (UserAccount, message)."""
    clean_email = (email or "").strip().lower()
    if not clean_email or not password:
        return None, "Please enter both email and password."

    conn = _connect(db_path)
    try:
        row = conn.execute(
            "SELECT id, name, email, password_hash, salt, preferred_tournament, created_at FROM users WHERE email = ?",
            (clean_email,),
        ).fetchone()
    finally:
        conn.close()

    if not row:
        return None, "No account found with that email. Please Sign Up first."

    uid, name, db_email, stored_hash, salt_hex, pref_tourn, created_at = row
    candidate = _hash_password(password, salt_hex)
    if not hmac.compare_digest(candidate, stored_hash):
        return None, "Incorrect password. Please try again."

    return UserAccount(
        user_id=uid,
        name=name,
        email=db_email,
        preferred_tournament=pref_tourn,
        created_at=created_at,
    ), "Signed in successfully!"


def is_owner_account(
    email: str,
    db_path: Optional[Path] = None,
) -> bool:
    """Return True if `email` matches OWNER_EMAIL or is the primary owner account (id == 1)."""
    clean_email = (email or "").strip().lower()
    if not clean_email:
        return False
    owner_env = (os.getenv("OWNER_EMAIL") or "").strip().lower()
    if owner_env:
        return clean_email == owner_env
    conn = _connect(db_path)
    try:
        row = conn.execute("SELECT email FROM users ORDER BY id ASC LIMIT 1").fetchone()
    finally:
        conn.close()
    return bool(row and row[0].strip().lower() == clean_email)


def get_recent_signups(
    limit: int = 25,
    db_path: Optional[Path] = None,
) -> List[SignupRecord]:
    """Return the most recently signed-up users so the owner can see who registered."""
    conn = _connect(db_path)
    try:
        rows = conn.execute(
            "SELECT id, name, email, created_at FROM users ORDER BY id DESC LIMIT ?",
            (max(1, int(limit)),),
        ).fetchall()
    finally:
        conn.close()
    return [
        SignupRecord(user_id=r[0], name=r[1], email=r[2], created_at=r[3])
        for r in rows
    ]


def update_user_tournament(
    email: str,
    tournament: str,
    db_path: Optional[Path] = None,
) -> None:
    """Persist the user's preferred tournament ('IPL T20' or 'World Cup')."""
    clean_email = (email or "").strip().lower()
    if not clean_email:
        return
    conn = _connect(db_path)
    try:
        conn.execute(
            "UPDATE users SET preferred_tournament = ? WHERE email = ?",
            (tournament, clean_email),
        )
        conn.commit()
    finally:
        conn.close()


_DEFAULT_PREFS: Dict[str, Any] = {
    "fav_teams": ["IND", "CSK"],
    "fav_players": ["Virat Kohli", "Jasprit Bumrah"],
    "saved_matches": [],
    "reminders": [],
    "theme": "Dark",
    "notify_wickets": True,
    "notify_innings": True,
    "notify_results": True,
}


def get_user_preferences(
    email: str,
    db_path: Optional[Path] = None,
) -> Dict[str, Any]:
    """Load saved favourite teams, players, matches, reminders, and alert preferences."""
    clean_email = (email or "").strip().lower()
    if not clean_email:
        return dict(_DEFAULT_PREFS)
    conn = _connect(db_path)
    try:
        row = conn.execute(
            "SELECT fav_teams, fav_players, saved_matches, reminders, theme, notify_wickets, notify_innings, notify_results FROM user_preferences WHERE email = ?",
            (clean_email,),
        ).fetchone()
    finally:
        conn.close()
    if not row:
        return dict(_DEFAULT_PREFS)
    return {
        "fav_teams": json.loads(row[0] or "[]"),
        "fav_players": json.loads(row[1] or "[]"),
        "saved_matches": json.loads(row[2] or "[]"),
        "reminders": json.loads(row[3] or "[]"),
        "theme": row[4] or "Dark",
        "notify_wickets": bool(row[5]),
        "notify_innings": bool(row[6]),
        "notify_results": bool(row[7]),
    }


def save_user_preferences(
    email: str,
    prefs: Dict[str, Any],
    db_path: Optional[Path] = None,
) -> Dict[str, Any]:
    """Persist user preferences (favourites, saved matches, theme, notifications) to SQLite."""
    clean_email = (email or "").strip().lower()
    merged = {**_DEFAULT_PREFS, **prefs}
    if not clean_email:
        return merged
    conn = _connect(db_path)
    try:
        conn.execute(
            """
            INSERT INTO user_preferences (email, fav_teams, fav_players, saved_matches, reminders, theme, notify_wickets, notify_innings, notify_results)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(email) DO UPDATE SET
                fav_teams=excluded.fav_teams,
                fav_players=excluded.fav_players,
                saved_matches=excluded.saved_matches,
                reminders=excluded.reminders,
                theme=excluded.theme,
                notify_wickets=excluded.notify_wickets,
                notify_innings=excluded.notify_innings,
                notify_results=excluded.notify_results
            """,
            (
                clean_email,
                json.dumps(merged.get("fav_teams", [])),
                json.dumps(merged.get("fav_players", [])),
                json.dumps(merged.get("saved_matches", [])),
                json.dumps(merged.get("reminders", [])),
                str(merged.get("theme", "Dark")),
                1 if merged.get("notify_wickets", True) else 0,
                1 if merged.get("notify_innings", True) else 0,
                1 if merged.get("notify_results", True) else 0,
            ),
        )
        conn.commit()
    finally:
        conn.close()
    return merged


def _session_secret() -> bytes:
    return (os.getenv("SESSION_SECRET") or os.getenv("CRICKET_API_KEY") or "cricketverse-local-secret").encode("utf-8")


def issue_session_token(email: str) -> str:
    clean_email = (email or "").strip().lower()
    sig = hmac.new(_session_secret(), clean_email.encode("utf-8"), hashlib.sha256).hexdigest()
    return f"{clean_email}|{sig}"


def verify_session_token(token: str, db_path: Optional[Path] = None) -> Optional[UserAccount]:
    if not token or "|" not in token:
        return None
    email, sig = token.rsplit("|", 1)
    expected = hmac.new(_session_secret(), email.encode("utf-8"), hashlib.sha256).hexdigest()
    if not hmac.compare_digest(sig, expected):
        return None
    conn = _connect(db_path)
    try:
        row = conn.execute(
            "SELECT id, name, email, preferred_tournament, created_at FROM users WHERE email = ?",
            (email,),
        ).fetchone()
    finally:
        conn.close()
    if not row:
        return None
    return UserAccount(user_id=row[0], name=row[1], email=row[2], preferred_tournament=row[3], created_at=row[4])


if __name__ == "__main__":
    records = get_recent_signups(limit=100)
    print(f"=== Sports Live Registered Users ({len(records)}) ===")
    if not records:
        print("No users have signed up yet.")
    else:
        for rec in records:
            print(f"[{rec.user_id}] {rec.notification_message}")
