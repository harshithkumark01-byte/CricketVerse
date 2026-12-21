"""CRICKETVERSE — Real-Time Starlette + WebSocket Backend & Live Cricket Platform."""

import asyncio
from contextlib import asynccontextmanager
import os
import time
from typing import Any, Dict, List, Optional, Set
from dotenv import load_dotenv
from starlette.applications import Starlette
from starlette.requests import Request
from starlette.responses import HTMLResponse, JSONResponse, PlainTextResponse, Response
from starlette.routing import Route, WebSocketRoute
from starlette.websockets import WebSocket, WebSocketDisconnect
import uvicorn

from src.api.cricket_api import TEAM_IMAGE_URLS, fetch_live_matches
from src.auth.user_store import (
    UserAccount,
    authenticate_user,
    create_user,
    get_recent_signups,
    get_user_preferences,
    is_owner_account,
    issue_session_token,
    save_user_preferences,
    verify_session_token,
)
from src.data.cricket_data import (
    PLAYERS,
    TEAMS,
    get_ipl_hub_data,
    get_player_career_profile,
    get_team_profile,
    get_world_cup_hub_data,
)
from src.media.video_highlights import (
    NEWS_CATEGORIES,
    OFFICIAL_BROADCASTERS,
    VIDEO_CATEGORIES,
    classify_video_meta,
    fetch_cricket_highlights,
    fetch_cricket_news,
    fetch_live_youtube_streams,
)
from src.simulator.live_engine import (
    MatchState,
    advance_overs,
    create_completed_matches,
    create_default_live_matches,
    create_upcoming_matches,
    step_ball,
)
from src.ui.theme import render_cricketverse_html

load_dotenv()


def _serialize_match(m: MatchState) -> Dict[str, Any]:
    ta = get_team_profile(m.team_a)
    tb = get_team_profile(m.team_b)
    bat_prof = get_team_profile(m.batting_team)
    wp = m.latest_win_prob()
    max_balls = max(6, m.max_overs * 6)
    if m.status == "UPCOMING":
        chase_note = m.api_status_note or f"Upcoming {m.match_format} fixture"
    elif m.status == "COMPLETED":
        chase_note = m.result_text or m.api_status_note or "Match Completed"
    elif m.innings == 2 and m.target is not None:
        runs_rem = max(0, m.target - m.runs)
        balls_rem = max(0, max_balls - m.balls_bowled)
        chase_note = f"Target: {m.target} • Required: {runs_rem} runs from {balls_rem} balls (RRR {wp.required_rr:.2f})"
    else:
        suffix = f" • {m.api_status_note}" if m.api_status_note else ""
        chase_note = f"1st Innings • Projected Par {max(140, int(wp.current_rr * m.max_overs))}{suffix}"

    return {
        "match_id": m.match_id,
        "title": m.title,
        "team_a": m.team_a,
        "team_b": m.team_b,
        "team_a_name": ta.name,
        "team_b_name": tb.name,
        "team_a_color": ta.primary_color,
        "team_b_color": tb.primary_color,
        "team_a_secondary": ta.secondary_color,
        "team_b_secondary": tb.secondary_color,
        "team_a_logo": TEAM_IMAGE_URLS.get(m.team_a, ""),
        "team_b_logo": TEAM_IMAGE_URLS.get(m.team_b, ""),
        "venue_name": m.venue_name,
        "innings": m.innings,
        "batting_team": m.batting_team,
        "batting_team_name": bat_prof.name,
        "bowling_team": m.bowling_team,
        "runs": m.runs,
        "wickets": m.wickets,
        "balls_bowled": m.balls_bowled,
        "overs_str": m.overs_str,
        "crr": round(float(wp.current_rr or 0.0), 2),
        "rrr": round(float(wp.required_rr or 0.0), 2),
        "target": m.target,
        "first_innings_score": m.first_innings_score,
        "first_innings_wickets": m.first_innings_wickets,
        "first_innings_overs": m.first_innings_overs,
        "first_innings_team": m.first_innings_team,
        "status": m.status,
        "result_text": m.result_text,
        "chase_note": chase_note,
        "striker": m.striker,
        "non_striker": m.non_striker,
        "current_bowler": m.current_bowler,
        "partnership_runs": m.partnership_runs,
        "partnership_balls": m.partnership_balls,
        "last_6_balls": list(m.last_6_balls),
        "extras_runs": getattr(m, "extras_runs", 0),
        "wides": getattr(m, "wides", 0),
        "no_balls": getattr(m, "no_balls", 0),
        "fall_of_wickets": list(getattr(m, "fall_of_wickets", [])),
        "win_prob_a": round(float(wp.prob_team_a or 50.0), 1),
        "win_prob_b": round(float(wp.prob_team_b or 50.0), 1),
        "max_overs": m.max_overs,
        "match_format": m.match_format,
        "league": m.league,
        "source": m.source,
        "batters": [
            {
                "name": b.name,
                "runs": b.runs,
                "balls": b.balls,
                "fours": b.fours,
                "sixes": b.sixes,
                "out": b.out,
                "dismissal": b.dismissal,
                "strike_rate": b.strike_rate,
            }
            for b in m.batters.values()
        ],
        "bowlers": [
            {
                "name": bw.name,
                "balls": bw.balls,
                "overs_str": bw.overs_str,
                "runs": bw.runs,
                "wickets": bw.wickets,
                "economy": bw.economy,
            }
            for bw in m.bowlers.values()
        ],
        "ball_log": [
            {
                "innings": ev.innings,
                "over_ball": ev.over_ball,
                "batting_team": ev.batting_team,
                "batter": ev.batter,
                "bowler": ev.bowler,
                "runs": ev.runs,
                "is_wicket": ev.is_wicket,
                "is_four": ev.is_four,
                "is_six": ev.is_six,
                "is_extra": getattr(ev, "is_extra", False),
                "commentary": ev.commentary,
            }
            for ev in m.ball_log[:25]
        ],
    }


def _serialize_video(v: Any) -> Dict[str, Any]:
    meta = classify_video_meta(v)
    return {
        "video_id": v.video_id,
        "title": v.title,
        "channel_name": v.channel_name,
        "league": v.league,
        "published_at": v.published_at,
        "url": v.url,
        "thumbnail_url": v.thumbnail_url,
        "summary": v.summary,
        "category": meta["category"],
        "duration": meta["duration"],
    }


class CricketverseHub:
    """Thread-safe in-memory state + cache + WebSocket broadcaster for CRICKETVERSE."""

    def __init__(self) -> None:
        self.matches: Dict[str, MatchState] = {}
        self.clients: Set[WebSocket] = set()
        self.owner_clients: Set[WebSocket] = set()
        self.auto_live: bool = True
        self._video_cache: Dict[str, tuple[float, List[Dict[str, Any]]]] = {}
        self._stream_cache: Dict[str, tuple[float, List[Dict[str, Any]]]] = {}
        self._news_cache: Dict[str, tuple[float, List[Dict[str, Any]]]] = {}
        self._last_api_sync: float = 0.0
        self.reset_defaults()

    def reset_defaults(self) -> None:
        combined = create_default_live_matches()
        combined.update(create_upcoming_matches())
        combined.update(create_completed_matches())
        self.matches = combined

    def serialized_matches(self) -> Dict[str, Dict[str, Any]]:
        order = {"LIVE": 0, "UPCOMING": 1, "COMPLETED": 2}
        sorted_items = sorted(
            self.matches.items(),
            key=lambda kv: (order.get(kv[1].status, 3), 0 if kv[0] == "wc_playoff_can_uga" else 1),
        )
        return {k: _serialize_match(v) for k, v in sorted_items}

    def sync_external_apis_sync(self) -> None:
        for prov in ("cricapi", "sportmonks"):
            key = os.getenv("CRICKET_API_KEY" if prov == "cricapi" else "SPORTMONKS_API_KEY", "").strip()
            if not key:
                continue
            res = fetch_live_matches(api_key=key, provider=prov, previous_matches=self.matches)
            if not res.error and res.matches:
                self.matches.update(res.matches)
        self._last_api_sync = time.monotonic()

    def get_videos_sync(self, category: str = "All", query: str = "") -> List[Dict[str, Any]]:
        cache_key = f"{category}|{query.lower()}"
        now = time.monotonic()
        if cache_key in self._video_cache and now - self._video_cache[cache_key][0] < 180.0:
            return self._video_cache[cache_key][1]
        league = "IPL" if category == "IPL highlights" else ("INTL" if category == "World Cup highlights" else "ALL")
        raw_vids, _ = fetch_cricket_highlights(league_filter=league, search_query=query, limit_per_channel=6)
        items = [_serialize_video(v) for v in raw_vids]
        if category and category != "All":
            cat_filtered = [x for x in items if x["category"] == category]
            if cat_filtered:
                items = cat_filtered
        self._video_cache[cache_key] = (now, items)
        return items

    def get_live_streams_sync(self, query: str, league: str, extra_terms: List[str]) -> Dict[str, Any]:
        cache_key = f"{query}|{league}"
        now = time.monotonic()
        if cache_key in self._stream_cache and now - self._stream_cache[cache_key][0] < 90.0:
            streams = self._stream_cache[cache_key][1]
        else:
            raw_streams, _ = fetch_live_youtube_streams(
                query=query,
                league=league,
                limit=4,
                extra_terms=extra_terms,
            )
            streams = [_serialize_video(s) for s in raw_streams]
            self._stream_cache[cache_key] = (now, streams)

        fallback_list = self.get_videos_sync("World Cup highlights" if league != "IPL" else "IPL highlights", "")
        if not fallback_list:
            fallback_list = self.get_videos_sync("All", "")
        return {
            "streams": streams,
            "fallback_video": fallback_list[0] if fallback_list else None,
        }

    def get_news_sync(self, category: str = "All") -> List[Dict[str, Any]]:
        now = time.monotonic()
        if category in self._news_cache and now - self._news_cache[category][0] < 180.0:
            return self._news_cache[category][1]
        items = fetch_cricket_news(category=category, limit=18)
        self._news_cache[category] = (now, items)
        return items

    async def broadcast(self, payload: Dict[str, Any]) -> None:
        if not self.clients:
            return
        dead: List[WebSocket] = []
        for ws in list(self.clients):
            try:
                await ws.send_json(payload)
            except Exception:
                dead.append(ws)
        for ws in dead:
            self.clients.discard(ws)


    async def broadcast_owner_signup(self, payload: Dict[str, Any]) -> None:
        if not self.owner_clients:
            return
        dead: List[WebSocket] = []
        for ws in list(self.owner_clients):
            try:
                await ws.send_json(payload)
            except Exception:
                dead.append(ws)
        for ws in dead:
            self.owner_clients.discard(ws)

    async def _broadcast_loop_noop(self) -> None:
        return None


HUB = CricketverseHub()


async def _live_ticker_loop() -> None:
    await asyncio.to_thread(HUB.sync_external_apis_sync)
    while True:
        await asyncio.sleep(2.5)
        alerts: List[Dict[str, str]] = []
        if HUB.auto_live:
            for m in HUB.matches.values():
                if m.source == "SIMULATOR" and m.status == "LIVE":
                    prev_inn = m.innings
                    prev_wkts = m.wickets
                    step_ball(m)
                    if m.status == "COMPLETED":
                        alerts.append({"kind": "RESULT", "text": f"{m.title}: {m.result_text}"})
                    elif m.innings != prev_inn:
                        alerts.append({"kind": "INNINGS", "text": f"{m.title}: Innings break! Target {m.target}"})
                    elif m.wickets > prev_wkts and m.ball_log:
                        alerts.append({"kind": "WICKET", "text": f"{m.team_a} vs {m.team_b}: {m.ball_log[0].commentary}"})

        if time.monotonic() - HUB._last_api_sync >= 25.0:
            await asyncio.to_thread(HUB.sync_external_apis_sync)

        if HUB.clients:
            await HUB.broadcast({"type": "tick", "matches": HUB.serialized_matches(), "alerts": alerts})


@asynccontextmanager
async def lifespan(_app: Starlette):
    task = asyncio.create_task(_live_ticker_loop())
    try:
        yield
    finally:
        task.cancel()


def _current_user(request: Request) -> Optional[UserAccount]:
    token = request.cookies.get("cv_session") or ""
    return verify_session_token(token)


def _public_base_url(request: Request) -> str:
    base = str(request.base_url).rstrip("/")
    fwd_proto = (request.headers.get("x-forwarded-proto") or "").split(",")[0].strip().lower()
    if fwd_proto == "https" and base.startswith("http://"):
        base = "https://" + base[len("http://"):]
    return base


async def homepage(request: Request) -> HTMLResponse:
    base_url = _public_base_url(request)
    g_verify = (os.getenv("GOOGLE_SITE_VERIFICATION") or "6AydKrl0ab2D-Zjr2P7brKr9R6C3rZpuRpUjZSqz1eI").strip()
    return HTMLResponse(render_cricketverse_html(base_url=base_url, google_verification=g_verify))


async def google_verify_file(_request: Request) -> PlainTextResponse:
    return PlainTextResponse("google-site-verification: google6e440957cd31dcff.html")


async def healthcheck(_request: Request) -> JSONResponse:
    return JSONResponse({"status": "ok", "service": "CRICKETVERSE"})


async def robots_txt(request: Request) -> PlainTextResponse:
    base_url = _public_base_url(request)
    return PlainTextResponse(f"User-agent: *\nAllow: /\nSitemap: {base_url}/sitemap.xml\n")


async def sitemap_xml(request: Request) -> Response:
    base_url = _public_base_url(request)
    xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f'  <url><loc>{base_url}/</loc><changefreq>hourly</changefreq><priority>1.0</priority></url>\n'
        "</urlset>\n"
    )
    return Response(content=xml, media_type="application/xml")


async def api_bootstrap(request: Request) -> JSONResponse:
    user = _current_user(request)
    prefs = get_user_preferences(user.email) if user else get_user_preferences("")
    videos, news = await asyncio.gather(
        asyncio.to_thread(HUB.get_videos_sync, "All", ""),
        asyncio.to_thread(HUB.get_news_sync, "All"),
    )
    players = [p for p in (get_player_career_profile(pl.player_id) for pl in PLAYERS) if p is not None]
    return JSONResponse(
        {
            "matches": HUB.serialized_matches(),
            "default_match_id": "wc_playoff_can_uga",
            "broadcasters": OFFICIAL_BROADCASTERS,
            "ipl_hub": get_ipl_hub_data(),
            "world_cup_hub": get_world_cup_hub_data(),
            "teams": {
                t.code: {
                    "code": t.code,
                    "name": t.name,
                    "primary_color": t.primary_color,
                    "secondary_color": t.secondary_color,
                    "league": t.league,
                }
                for t in TEAMS.values()
            },
            "team_logos": TEAM_IMAGE_URLS,
            "players": players,
            "videos": videos,
            "video_categories": VIDEO_CATEGORIES,
            "news": news,
            "news_categories": NEWS_CATEGORIES,
            "user": {
                "name": user.name,
                "email": user.email,
                "is_owner": is_owner_account(user.email),
            } if user else None,
            "preferences": prefs,
        }
    )


async def api_match_detail(request: Request) -> JSONResponse:
    mid = request.path_params["match_id"]
    m = HUB.matches.get(mid)
    if not m:
        return JSONResponse({"error": "Match not found"}, status_code=404)
    return JSONResponse({"match": _serialize_match(m)})


async def api_match_control(request: Request) -> JSONResponse:
    mid = request.path_params["match_id"]
    body = await request.json()
    action = str(body.get("action") or "")
    m = HUB.matches.get(mid)
    if action == "toggle_auto":
        HUB.auto_live = not HUB.auto_live
    elif action == "sync_api":
        await asyncio.to_thread(HUB.sync_external_apis_sync)
    elif action == "reset":
        defaults = create_default_live_matches()
        if mid in defaults:
            HUB.matches[mid] = defaults[mid]
    elif m and m.source == "SIMULATOR":
        if action == "step_ball":
            step_ball(m)
        elif action == "advance_over":
            advance_overs(m, overs=1)
    return JSONResponse({"auto_live": HUB.auto_live, "matches": HUB.serialized_matches()})


async def api_live_streams(request: Request) -> JSONResponse:
    q = request.query_params.get("q", "cricket live match")
    league = request.query_params.get("league", "INTL")
    teams_raw = request.query_params.get("teams", "")
    extra = [t.strip() for t in teams_raw.split(",") if t.strip()]
    result = await asyncio.to_thread(HUB.get_live_streams_sync, q, league, extra)
    return JSONResponse(result)


async def api_videos(request: Request) -> JSONResponse:
    cat = request.query_params.get("category", "All")
    q = request.query_params.get("q", "")
    videos = await asyncio.to_thread(HUB.get_videos_sync, cat, q)
    return JSONResponse({"videos": videos})


async def api_news(request: Request) -> JSONResponse:
    cat = request.query_params.get("category", "All")
    news = await asyncio.to_thread(HUB.get_news_sync, cat)
    return JSONResponse({"news": news})


async def api_player_detail(request: Request) -> JSONResponse:
    pid = request.path_params["player_id"]
    prof = get_player_career_profile(pid)
    if not prof:
        return JSONResponse({"error": "Player not found"}, status_code=404)
    return JSONResponse({"player": prof})


async def api_search(request: Request) -> JSONResponse:
    q = (request.query_params.get("q") or "").strip().lower()
    if not q:
        return JSONResponse({"matches": [], "players": [], "teams": []})
    matches = [
        {"match_id": m.match_id, "title": m.title, "status": m.status}
        for m in HUB.matches.values()
        if q in m.title.lower() or q in m.team_a.lower() or q in m.team_b.lower()
    ][:6]
    players = [
        {"player_id": p.player_id, "name": p.name, "team": p.team, "role": p.role}
        for p in PLAYERS
        if q in p.name.lower() or q in p.team.lower() or q in p.role.lower()
    ][:8]
    teams = [
        {"code": t.code, "name": t.name, "league": t.league}
        for t in TEAMS.values()
        if q in t.name.lower() or q in t.code.lower()
    ][:6]
    return JSONResponse({"matches": matches, "players": players, "teams": teams})


async def api_auth_signup(request: Request) -> JSONResponse:
    body = await request.json()
    name = str(body.get("name") or "")
    email = str(body.get("email") or "")
    password = str(body.get("password") or "")
    ok, msg = create_user(name, email, password)
    if not ok:
        return JSONResponse({"ok": False, "message": msg}, status_code=400)
    user, _ = authenticate_user(email, password)
    token = issue_session_token(user.email) if user else ""
    prefs = get_user_preferences(user.email) if user else {}
    owner_flag = is_owner_account(user.email) if user else False
    if user:
        await HUB.broadcast_owner_signup(
            {
                "type": "owner_signup",
                "message": f"🆕 New user signed up: {user.name} ({user.email})",
                "signup": {
                    "user_id": user.user_id,
                    "name": user.name,
                    "email": user.email,
                    "created_at": user.created_at,
                    "message": f"New user signed up: {user.name} ({user.email})",
                },
            }
        )
    resp = JSONResponse(
        {
            "ok": True,
            "user": {"name": user.name, "email": user.email, "is_owner": owner_flag},
            "preferences": prefs,
        }
    )
    if token:
        resp.set_cookie("cv_session", token, httponly=True, samesite="lax", max_age=86400 * 14)
    return resp


async def api_auth_login(request: Request) -> JSONResponse:
    body = await request.json()
    email = str(body.get("email") or "")
    password = str(body.get("password") or "")
    user, msg = authenticate_user(email, password)
    if not user:
        return JSONResponse({"ok": False, "message": msg}, status_code=401)
    token = issue_session_token(user.email)
    prefs = get_user_preferences(user.email)
    resp = JSONResponse(
        {
            "ok": True,
            "user": {
                "name": user.name,
                "email": user.email,
                "is_owner": is_owner_account(user.email),
            },
            "preferences": prefs,
        }
    )
    resp.set_cookie("cv_session", token, httponly=True, samesite="lax", max_age=86400 * 14)
    return resp


async def api_owner_signups(request: Request) -> JSONResponse:
    user = _current_user(request)
    admin_code = (os.getenv("ADMIN_PASSCODE") or "").strip()
    supplied_code = (request.headers.get("x-admin-passcode") or "").strip()
    is_auth_owner = bool(user and is_owner_account(user.email))
    is_passcode_ok = bool(admin_code and supplied_code == admin_code)
    if not (is_auth_owner or is_passcode_ok):
        return JSONResponse({"ok": False, "message": "Owner access required."}, status_code=403)
    records = get_recent_signups(limit=100)
    return JSONResponse(
        {
            "ok": True,
            "signups": [
                {
                    "user_id": r.user_id,
                    "name": r.name,
                    "email": r.email,
                    "created_at": r.created_at,
                    "message": r.notification_message,
                }
                for r in records
            ],
        }
    )


async def api_auth_logout(_request: Request) -> JSONResponse:
    resp = JSONResponse({"ok": True})
    resp.delete_cookie("cv_session")
    return resp


async def api_preferences(request: Request) -> JSONResponse:
    body = await request.json()
    user = _current_user(request)
    saved = save_user_preferences(user.email if user else "", body)
    return JSONResponse({"ok": True, "preferences": saved})


async def ws_live(websocket: WebSocket) -> None:
    await websocket.accept()
    HUB.clients.add(websocket)
    token = websocket.cookies.get("cv_session") or ""
    ws_user = verify_session_token(token)
    if ws_user and is_owner_account(ws_user.email):
        HUB.owner_clients.add(websocket)
    try:
        await websocket.send_json({"type": "tick", "matches": HUB.serialized_matches(), "alerts": []})
        while True:
            await websocket.receive_text()
    except WebSocketDisconnect:
        HUB.clients.discard(websocket)
        HUB.owner_clients.discard(websocket)
    except Exception:
        HUB.clients.discard(websocket)
        HUB.owner_clients.discard(websocket)


routes = [
    Route("/", homepage),
    Route("/google6e440957cd31dcff.html", google_verify_file),
    Route("/health", healthcheck),
    Route("/robots.txt", robots_txt),
    Route("/sitemap.xml", sitemap_xml),
    Route("/api/bootstrap", api_bootstrap),
    Route("/api/matches/{match_id}", api_match_detail),
    Route("/api/matches/{match_id}/control", api_match_control, methods=["POST"]),
    Route("/api/live-streams", api_live_streams),
    Route("/api/videos", api_videos),
    Route("/api/news", api_news),
    Route("/api/players/{player_id}", api_player_detail),
    Route("/api/search", api_search),
    Route("/api/auth/signup", api_auth_signup, methods=["POST"]),
    Route("/api/auth/login", api_auth_login, methods=["POST"]),
    Route("/api/auth/logout", api_auth_logout, methods=["POST"]),
    Route("/api/owner/signups", api_owner_signups),
    Route("/api/preferences", api_preferences, methods=["POST"]),
    WebSocketRoute("/ws/live", ws_live),
]

asgi_app = Starlette(routes=routes, lifespan=lifespan)

if __name__ == "__main__":
    uvicorn.run(asgi_app, host="0.0.0.0", port=int(os.getenv("PORT", "8501")))

