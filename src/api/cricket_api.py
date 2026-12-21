"""Live Cricket API Client & Normalizer for CricAPI (CricketData.org) and Sportmonks v2."""

from dataclasses import dataclass, field
import os
from typing import Any, Dict, List, Optional, Tuple
import requests

from src.data.cricket_data import get_team_profile, register_team_name, resolve_team_code
from src.simulator.live_engine import (
    BallEvent,
    BatterLine,
    BowlerLine,
    MatchState,
    OverSnapshot,
)

CRICAPI_BASE_URL = "https://api.cricapi.com/v1"
SPORTMONKS_BASE_URL = "https://cricket.sportmonks.com/api/v2.0"
TEAM_IMAGE_URLS: Dict[str, str] = {}


@dataclass
class LiveAPIResult:
    matches: Dict[str, MatchState] = field(default_factory=dict)
    provider: str = "NONE"
    error: Optional[str] = None
    rate_limit_info: str = ""


def overs_to_balls(overs_val: Any) -> int:
    """Convert cricket overs notation (e.g. 17.4 -> 106 balls, 20 -> 120 balls) to integer balls."""
    if overs_val is None or overs_val == "":
        return 0
    try:
        text = str(overs_val).strip()
        if "." in text:
            whole_s, part_s = text.split(".", 1)
            whole = int(whole_s or 0)
            balls_part = int(part_s[:1]) if part_s else 0
            balls_part = max(0, min(5, balls_part))
            return max(0, whole * 6 + balls_part)
        return max(0, int(float(text)) * 6)
    except (ValueError, TypeError):
        return 0


def _format_to_max_overs(match_type: str) -> Tuple[str, int]:
    fmt = (match_type or "t20").strip().lower()
    if "odi" in fmt or "one day" in fmt or "list a" in fmt:
        return "ODI", 50
    if "t10" in fmt:
        return "T10", 10
    if "100" in fmt or "hundred" in fmt:
        return "100B", 17
    if "test" in fmt or "first class" in fmt:
        return "TEST", 90
    return "T20", 20


def _match_inning_to_team(inning_label: str, team_a_name: str, team_a_code: str, team_b_name: str, team_b_code: str) -> str:
    label_l = (inning_label or "").lower()
    if team_a_name.lower() in label_l or team_a_code.lower() in label_l.split():
        return team_a_code
    if team_b_name.lower() in label_l or team_b_code.lower() in label_l.split():
        return team_b_code
    return team_a_code


def _extract_cricapi_team_pair(item: Dict[str, Any]) -> Tuple[str, str, str, str]:
    teams_list = item.get("teams") or []
    team_info = item.get("teamInfo") or []

    name_a = str(teams_list[0]) if len(teams_list) > 0 else "Team A"
    name_b = str(teams_list[1]) if len(teams_list) > 1 else "Team B"

    short_a = None
    short_b = None
    for info in team_info:
        iname = str(info.get("name", ""))
        ishort = info.get("shortname")
        if iname.lower() == name_a.lower():
            short_a = ishort
        elif iname.lower() == name_b.lower():
            short_b = ishort

    code_a = resolve_team_code(name_a, short_a)
    code_b = resolve_team_code(name_b, short_b)
    if code_a == code_b:
        code_b = f"{code_b}2"

    register_team_name(code_a, name_a)
    register_team_name(code_b, name_b)
    for info in team_info:
        iname = str(info.get("name", "")).lower()
        img_url = str(info.get("img") or "").strip()
        if img_url and "http" in img_url:
            if iname == name_a.lower():
                TEAM_IMAGE_URLS[code_a] = img_url
            elif iname == name_b.lower():
                TEAM_IMAGE_URLS[code_b] = img_url
    return code_a, name_a, code_b, name_b


def _merge_live_history(state: MatchState, prev: Optional[MatchState]) -> MatchState:
    """Preserve timeline & ball feed across live API polls and append new points on progress."""
    if prev is None:
        wp = state.latest_win_prob()
        if state.balls_bowled > 0:
            state.over_history.append(
                OverSnapshot(
                    innings=state.innings,
                    over=max(1, (state.balls_bowled + 5) // 6),
                    batting_team=state.batting_team,
                    runs_in_over=state.runs,
                    wickets_in_over=state.wickets,
                    cumulative_runs=state.runs,
                    cumulative_wickets=state.wickets,
                    run_rate=wp.current_rr,
                    win_prob_a=wp.prob_team_a,
                    win_prob_b=wp.prob_team_b,
                )
            )
        return state

    state.over_history = list(prev.over_history)
    state.ball_log = list(prev.ball_log)
    state.last_6_balls = list(prev.last_6_balls)

    # Preserve scorecard details if new poll didn't include them
    if not state.batters and prev.batters:
        state.batters = prev.batters
        state.striker = prev.striker
        state.non_striker = prev.non_striker
    if not state.bowlers and prev.bowlers:
        state.bowlers = prev.bowlers
        state.current_bowler = prev.current_bowler

    changed = (
        state.innings != prev.innings
        or state.balls_bowled != prev.balls_bowled
        or state.runs != prev.runs
        or state.wickets != prev.wickets
    )
    if changed:
        wp = state.latest_win_prob()
        delta_runs = max(0, state.runs - prev.runs) if state.innings == prev.innings else state.runs
        delta_wkts = max(0, state.wickets - prev.wickets) if state.innings == prev.innings else state.wickets
        cur_over = max(1, (state.balls_bowled + 5) // 6)

        if not state.over_history or state.over_history[-1].over != cur_over or state.over_history[-1].innings != state.innings:
            state.over_history.append(
                OverSnapshot(
                    innings=state.innings,
                    over=cur_over,
                    batting_team=state.batting_team,
                    runs_in_over=delta_runs,
                    wickets_in_over=delta_wkts,
                    cumulative_runs=state.runs,
                    cumulative_wickets=state.wickets,
                    run_rate=wp.current_rr,
                    win_prob_a=wp.prob_team_a,
                    win_prob_b=wp.prob_team_b,
                )
            )
        else:
            last = state.over_history[-1]
            state.over_history[-1] = OverSnapshot(
                innings=state.innings,
                over=cur_over,
                batting_team=state.batting_team,
                runs_in_over=last.runs_in_over + delta_runs,
                wickets_in_over=last.wickets_in_over + delta_wkts,
                cumulative_runs=state.runs,
                cumulative_wickets=state.wickets,
                run_rate=wp.current_rr,
                win_prob_a=wp.prob_team_a,
                win_prob_b=wp.prob_team_b,
            )

        token = "W" if delta_wkts > 0 else ("6" if delta_runs == 6 else ("4" if delta_runs == 4 else ("•" if delta_runs == 0 else str(delta_runs))))
        state.last_6_balls = (state.last_6_balls + [token])[-6:]
        state.ball_log.insert(
            0,
            BallEvent(
                innings=state.innings,
                over_ball=state.overs_str,
                batting_team=state.batting_team,
                batter=state.striker or state.batting_team,
                bowler=state.current_bowler or state.bowling_team,
                runs=delta_runs,
                is_wicket=delta_wkts > 0,
                is_four=delta_runs == 4,
                is_six=delta_runs == 6,
                commentary=f"Live API update: {state.batting_team} {state.runs}/{state.wickets} ({state.overs_str} ov). {state.api_status_note}".strip(),
                win_prob_a=wp.prob_team_a,
                win_prob_b=wp.prob_team_b,
            ),
        )
        state.ball_log = state.ball_log[:60]

    return state


def _parse_cricapi_match(item: Dict[str, Any], prev: Optional[MatchState] = None) -> MatchState:
    ext_id = str(item.get("id", "unknown"))
    code_a, name_a, code_b, name_b = _extract_cricapi_team_pair(item)
    match_format, max_overs = _format_to_max_overs(str(item.get("matchType", "t20")))
    venue_name = str(item.get("venue") or "International Cricket Ground")
    status_note = str(item.get("status") or "")
    match_ended = bool(item.get("matchEnded", False))
    scores: List[Dict[str, Any]] = item.get("score") or []

    innings = 1
    bat_team = code_a
    bowl_team = code_b
    runs = 0
    wickets = 0
    balls_bowled = 0
    target = None
    first_score = None
    first_wkts = None
    first_overs = None
    first_team = None

    if len(scores) == 1:
        s1 = scores[0]
        bat_team = _match_inning_to_team(str(s1.get("inning", "")), name_a, code_a, name_b, code_b)
        bowl_team = code_b if bat_team == code_a else code_a
        runs = int(s1.get("r") or 0)
        wickets = int(s1.get("w") or 0)
        balls_bowled = overs_to_balls(s1.get("o"))
    elif len(scores) >= 2:
        # Use latest two innings; ensure completed innings is treated as 1st innings if reversed
        s1, s2 = scores[-2], scores[-1]
        max_balls = max_overs * 6
        s1_done = overs_to_balls(s1.get("o")) >= max_balls or int(s1.get("w") or 0) >= 10
        s2_done = overs_to_balls(s2.get("o")) >= max_balls or int(s2.get("w") or 0) >= 10
        if s2_done and not s1_done and not match_ended:
            s1, s2 = s2, s1

        first_team = _match_inning_to_team(str(s1.get("inning", "")), name_a, code_a, name_b, code_b)
        first_score = int(s1.get("r") or 0)
        first_wkts = int(s1.get("w") or 0)
        first_overs = str(s1.get("o") or "0.0")

        innings = 2
        bat_team = _match_inning_to_team(str(s2.get("inning", "")), name_a, code_a, name_b, code_b)
        if bat_team == first_team:
            bat_team = code_b if first_team == code_a else code_a
        bowl_team = first_team
        runs = int(s2.get("r") or 0)
        wickets = int(s2.get("w") or 0)
        balls_bowled = overs_to_balls(s2.get("o"))
        target = first_score + 1

    match_status = "COMPLETED" if match_ended else "LIVE"
    result_text = status_note if match_ended else ""
    title_str = str(item.get("name") or f"{name_a} vs {name_b}")
    is_ipl = (
        get_team_profile(code_a).league == "IPL"
        or get_team_profile(code_b).league == "IPL"
        or "ipl" in title_str.lower()
        or "indian premier league" in title_str.lower()
    )

    state = MatchState(
        match_id=f"cricapi_{ext_id}",
        title=title_str,
        team_a=code_a,
        team_b=code_b,
        venue_name=venue_name,
        innings=innings,
        batting_team=bat_team,
        bowling_team=bowl_team,
        runs=runs,
        wickets=wickets,
        balls_bowled=balls_bowled,
        target=target,
        first_innings_score=first_score,
        first_innings_wickets=first_wkts,
        first_innings_overs=first_overs,
        first_innings_team=first_team,
        status=match_status,
        result_text=result_text,
        max_overs=max_overs,
        match_format=match_format,
        league="IPL" if is_ipl else "INTL",
        source="CRICAPI",
        api_status_note=status_note,
        external_match_id=ext_id,
    )
    return _merge_live_history(state, prev)


def fetch_cricapi_matches(
    api_key: str,
    previous_matches: Optional[Dict[str, MatchState]] = None,
    timeout: int = 12,
) -> LiveAPIResult:
    """Fetch current live and recent matches from CricAPI (CricketData.org)."""
    key = (api_key or "").strip()
    if not key:
        return LiveAPIResult(provider="CRICAPI", error="Missing CricAPI key.")

    try:
        resp = requests.get(
            f"{CRICAPI_BASE_URL}/currentMatches",
            params={"apikey": key, "offset": 0},
            timeout=timeout,
        )
        resp.raise_for_status()
        payload = resp.json()
    except Exception as exc:
        safe_msg = str(exc).replace(key, "***") if key else str(exc)
        return LiveAPIResult(provider="CRICAPI", error=f"CricAPI network/HTTP error: {safe_msg}")

    if payload.get("status") != "success":
        reason = payload.get("reason") or payload.get("message") or "Unknown CricAPI error"
        return LiveAPIResult(provider="CRICAPI", error=f"CricAPI error: {reason}")

    raw_matches = payload.get("data") or []
    info = payload.get("info") or {}
    hits_used = info.get("hitsUsed")
    hits_limit = info.get("hitsLimit")
    rate_info = f"Hits {hits_used}/{hits_limit}" if hits_used is not None and hits_limit is not None else ""

    # Prefer started matches; fall back to all matches if none have started yet
    started = [m for m in raw_matches if m.get("matchStarted")]
    selected = started if started else raw_matches

    prev_map = previous_matches or {}
    parsed: Dict[str, MatchState] = {}
    for item in selected[:12]:
        mid = f"cricapi_{item.get('id', 'unknown')}"
        parsed[mid] = _parse_cricapi_match(item, prev=prev_map.get(mid))

    if not parsed:
        return LiveAPIResult(provider="CRICAPI", error="No live or recent matches returned by CricAPI.", rate_limit_info=rate_info)

    return LiveAPIResult(matches=parsed, provider="CRICAPI", rate_limit_info=rate_info)


def enrich_cricapi_scorecard(
    state: MatchState,
    api_key: str,
    timeout: int = 12,
) -> MatchState:
    """Populate current batters & bowlers for a CricAPI match via match_scorecard."""
    key = (api_key or "").strip()
    if not key or not state.external_match_id or state.source != "CRICAPI":
        return state

    try:
        resp = requests.get(
            f"{CRICAPI_BASE_URL}/match_scorecard",
            params={"apikey": key, "id": state.external_match_id},
            timeout=timeout,
        )
        resp.raise_for_status()
        payload = resp.json()
    except Exception:
        return state

    if payload.get("status") != "success":
        return state

    scorecard = (payload.get("data") or {}).get("scorecard") or []
    if not scorecard:
        return state

    active_inn = scorecard[-1]
    batters: Dict[str, BatterLine] = {}
    not_out_names: List[str] = []
    for b in active_inn.get("batting") or []:
        batsman_obj = b.get("batsman") or {}
        name = str(batsman_obj.get("name") or b.get("name") or "").strip()
        if not name:
            continue
        dismissal = str(b.get("dismissal-text") or b.get("dismissal") or "not out").strip()
        is_out = dismissal.lower() not in ("not out", "batting", "")
        batters[name] = BatterLine(
            name=name,
            runs=int(b.get("r") or 0),
            balls=int(b.get("b") or 0),
            fours=int(b.get("4s") or 0),
            sixes=int(b.get("6s") or 0),
            out=is_out,
            dismissal=dismissal,
        )
        if not is_out:
            not_out_names.append(name)

    bowlers: Dict[str, BowlerLine] = {}
    last_bowler_name = ""
    for bw in active_inn.get("bowling") or []:
        bowler_obj = bw.get("bowler") or {}
        name = str(bowler_obj.get("name") or bw.get("name") or "").strip()
        if not name:
            continue
        bowlers[name] = BowlerLine(
            name=name,
            balls=overs_to_balls(bw.get("o")),
            runs=int(bw.get("r") or 0),
            wickets=int(bw.get("w") or 0),
        )
        last_bowler_name = name

    if batters:
        state.batters = batters
        if len(not_out_names) >= 1:
            state.striker = not_out_names[0]
        if len(not_out_names) >= 2:
            state.non_striker = not_out_names[1]
    if bowlers:
        state.bowlers = bowlers
        state.current_bowler = last_bowler_name

    return state


def _parse_sportmonks_match(item: Dict[str, Any], prev: Optional[MatchState] = None) -> MatchState:
    ext_id = str(item.get("id", "unknown"))
    local_team = item.get("localteam") or {}
    visitor_team = item.get("visitorteam") or {}

    name_a = str(local_team.get("name") or "Team A")
    name_b = str(visitor_team.get("name") or "Team B")
    code_a = resolve_team_code(name_a, local_team.get("code"))
    code_b = resolve_team_code(name_b, visitor_team.get("code"))
    if code_a == code_b:
        code_b = f"{code_b}2"
    register_team_name(code_a, name_a)
    register_team_name(code_b, name_b)
    if local_team.get("image_path"):
        TEAM_IMAGE_URLS[code_a] = str(local_team["image_path"]).strip()
    if visitor_team.get("image_path"):
        TEAM_IMAGE_URLS[code_b] = str(visitor_team["image_path"]).strip()

    local_id = local_team.get("id")
    visitor_id = visitor_team.get("id")
    id_to_code = {local_id: code_a, visitor_id: code_b}

    match_format, max_overs = _format_to_max_overs(str(item.get("type") or "T20"))
    venue_obj = item.get("venue") or {}
    venue_name = str(venue_obj.get("name") or "International Cricket Ground")
    if venue_obj.get("city") and venue_obj["city"].lower() not in venue_name.lower():
        venue_name = f"{venue_name}, {venue_obj['city']}"

    runs_list = sorted(item.get("runs") or [], key=lambda r: int(r.get("inning") or 1))

    innings = 1
    bat_team = code_a
    bowl_team = code_b
    runs = 0
    wickets = 0
    balls_bowled = 0
    target = None
    first_score = None
    first_wkts = None
    first_overs = None
    first_team = None

    if len(runs_list) == 1:
        r1 = runs_list[0]
        bat_team = id_to_code.get(r1.get("team_id"), code_a)
        bowl_team = code_b if bat_team == code_a else code_a
        runs = int(r1.get("score") or 0)
        wickets = int(r1.get("wickets") or 0)
        balls_bowled = overs_to_balls(r1.get("overs"))
    elif len(runs_list) >= 2:
        r1, r2 = runs_list[-2], runs_list[-1]
        first_team = id_to_code.get(r1.get("team_id"), code_a)
        first_score = int(r1.get("score") or 0)
        first_wkts = int(r1.get("wickets") or 0)
        first_overs = str(r1.get("overs") or "0.0")

        innings = 2
        bat_team = id_to_code.get(r2.get("team_id"), code_b if first_team == code_a else code_a)
        bowl_team = first_team
        runs = int(r2.get("score") or 0)
        wickets = int(r2.get("wickets") or 0)
        balls_bowled = overs_to_balls(r2.get("overs"))
        target = first_score + 1

    raw_status = str(item.get("status") or "").lower()
    note = str(item.get("note") or "")
    is_finished = raw_status in ("finished", "completed", "aban.", "abandoned")

    is_ipl = get_team_profile(code_a).league == "IPL" or get_team_profile(code_b).league == "IPL"
    state = MatchState(
        match_id=f"sportmonks_{ext_id}",
        title=f"{name_a} vs {name_b}",
        team_a=code_a,
        team_b=code_b,
        venue_name=venue_name,
        innings=innings,
        batting_team=bat_team,
        bowling_team=bowl_team,
        runs=runs,
        wickets=wickets,
        balls_bowled=balls_bowled,
        target=target,
        first_innings_score=first_score,
        first_innings_wickets=first_wkts,
        first_innings_overs=first_overs,
        first_innings_team=first_team,
        status="COMPLETED" if is_finished else "LIVE",
        result_text=note if is_finished else "",
        max_overs=max_overs,
        match_format=match_format,
        league="IPL" if is_ipl else "INTL",
        source="SPORTMONKS",
        api_status_note=note or str(item.get("status") or ""),
        external_match_id=ext_id,
    )

    # Parse batting / bowling if included
    batting_rows = item.get("batting") or []
    if batting_rows:
        batters: Dict[str, BatterLine] = {}
        active_names: List[str] = []
        for b in batting_rows:
            if b.get("team_id") not in (None, id_to_code_reverse(bat_team, local_id, code_a, visitor_id, code_b)):
                continue
            player_name = str((b.get("batsman") or {}).get("fullname") or b.get("player_name") or f"Player {b.get('player_id', '')}").strip()
            is_active = bool(b.get("active", False))
            batters[player_name] = BatterLine(
                name=player_name,
                runs=int(b.get("score") or 0),
                balls=int(b.get("ball") or 0),
                fours=int(b.get("four_x") or 0),
                sixes=int(b.get("six_x") or 0),
                out=not is_active and b.get("wicket_id") is not None,
                dismissal="not out" if is_active else "out",
            )
            if is_active:
                active_names.append(player_name)
        if batters:
            state.batters = batters
            if len(active_names) >= 1:
                state.striker = active_names[0]
            if len(active_names) >= 2:
                state.non_striker = active_names[1]

    bowling_rows = item.get("bowling") or []
    if bowling_rows:
        bowlers: Dict[str, BowlerLine] = {}
        active_bowler = ""
        for bw in bowling_rows:
            player_name = str((bw.get("bowler") or {}).get("fullname") or bw.get("player_name") or f"Bowler {bw.get('player_id', '')}").strip()
            bowlers[player_name] = BowlerLine(
                name=player_name,
                balls=overs_to_balls(bw.get("overs")),
                runs=int(bw.get("runs") or 0),
                wickets=int(bw.get("wickets") or 0),
            )
            if bw.get("active"):
                active_bowler = player_name
        if bowlers:
            state.bowlers = bowlers
            state.current_bowler = active_bowler or list(bowlers.keys())[-1]

    return _merge_live_history(state, prev)


def id_to_code_reverse(target_code: str, local_id: Any, code_a: str, visitor_id: Any, code_b: str) -> Any:
    if target_code == code_a:
        return local_id
    if target_code == code_b:
        return visitor_id
    return None


def fetch_sportmonks_matches(
    api_key: str,
    previous_matches: Optional[Dict[str, MatchState]] = None,
    timeout: int = 12,
) -> LiveAPIResult:
    """Fetch live matches from Sportmonks Cricket API v2."""
    key = (api_key or "").strip()
    if not key:
        return LiveAPIResult(provider="SPORTMONKS", error="Missing Sportmonks API token.")

    try:
        resp = requests.get(
            f"{SPORTMONKS_BASE_URL}/livescores",
            params={
                "api_token": key,
                "include": "localteam,visitorteam,runs,venue,batting,bowling",
            },
            timeout=timeout,
        )
        resp.raise_for_status()
        payload = resp.json()
    except Exception as exc:
        safe_msg = str(exc).replace(key, "***") if key else str(exc)
        return LiveAPIResult(provider="SPORTMONKS", error=f"Sportmonks network/HTTP error: {safe_msg}")

    if "error" in payload:
        err = payload["error"]
        msg = err.get("message") if isinstance(err, dict) else str(err)
        return LiveAPIResult(provider="SPORTMONKS", error=f"Sportmonks error: {msg}")

    raw_matches = payload.get("data") or []
    prev_map = previous_matches or {}
    parsed: Dict[str, MatchState] = {}
    for item in raw_matches[:12]:
        mid = f"sportmonks_{item.get('id', 'unknown')}"
        parsed[mid] = _parse_sportmonks_match(item, prev=prev_map.get(mid))

    if not parsed:
        return LiveAPIResult(provider="SPORTMONKS", error="No live matches currently returned by Sportmonks.")

    return LiveAPIResult(matches=parsed, provider="SPORTMONKS")


def fetch_live_matches(
    api_key: Optional[str] = None,
    provider: str = "auto",
    previous_matches: Optional[Dict[str, MatchState]] = None,
) -> LiveAPIResult:
    """Fetch live matches from the configured provider (CricAPI or Sportmonks)."""
    prov = (provider or os.getenv("CRICKET_API_PROVIDER") or "auto").strip().lower()
    key = (api_key or os.getenv("CRICKET_API_KEY") or "").strip()

    if prov == "sportmonks":
        sm_key = (api_key or os.getenv("SPORTMONKS_API_KEY") or key).strip()
        return fetch_sportmonks_matches(sm_key, previous_matches=previous_matches)

    if prov == "cricapi":
        return fetch_cricapi_matches(key, previous_matches=previous_matches)

    # Auto mode: use CricAPI if CRICKET_API_KEY is present, else Sportmonks if SPORTMONKS_API_KEY is present
    if key:
        return fetch_cricapi_matches(key, previous_matches=previous_matches)
    sm_env = (os.getenv("SPORTMONKS_API_KEY") or "").strip()
    if sm_env:
        return fetch_sportmonks_matches(sm_env, previous_matches=previous_matches)

    return LiveAPIResult(
        provider="NONE",
        error="No Live Cricket API key configured (set CRICKET_API_KEY or SPORTMONKS_API_KEY).",
    )
