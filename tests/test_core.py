"""Automated verification suite for Sports Live core engines."""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.ai.match_analyst import analyze_match
from src.analytics.team_comparison import compare_teams
from src.api.cricket_api import (
    enrich_cricapi_scorecard,
    fetch_cricapi_matches,
    fetch_live_matches,
    fetch_sportmonks_matches,
    overs_to_balls,
)
from src.auth.user_store import authenticate_user, create_user, get_recent_signups, update_user_tournament
from src.ui.theme import build_theme_css, get_theme_tokens, readable_team_color
from src.data.cricket_data import TEAMS, VENUES, get_player_by_name
from src.media.video_highlights import (
    extract_key_moments,
    extract_youtube_id,
    fetch_cricket_highlights,
    is_hls_url,
    parse_youtube_rss,
)
from src.models.performance_predictor import PerformanceMLPredictor
from src.models.win_probability import compute_win_probability
from src.recommendation.feed_engine import UserProfile, rank_feed_items
from src.simulator.live_engine import (
    advance_overs,
    create_completed_matches,
    create_default_live_matches,
    create_match,
    step_ball,
)


def test_live_match_simulator_progression():
    matches = create_default_live_matches()
    assert len(matches) >= 5
    assert "csk_mi_chepauk" in matches and matches["csk_mi_chepauk"].league == "IPL"
    assert "wc_playoff_can_uga" in matches
    m = matches["ind_aus_wankhede"]
    assert m.innings == 2
    assert m.target is not None and m.target > 100

    fresh = create_match("test_m", "IND", "ENG", "Wankhede Stadium, Mumbai", bat_first="IND", seed=12)
    step_ball(fresh)
    assert fresh.balls_bowled == 1
    assert len(fresh.ball_log) == 1

    advance_overs(fresh, overs=2)
    assert fresh.balls_bowled == 13
    assert len(fresh.over_history) >= 2


def test_win_probability_bounds_and_terminals():
    wp_1st = compute_win_probability("IND", "AUS", "Wankhede Stadium, Mumbai", 1, "IND", 110, 2, 60)
    assert abs((wp_1st.prob_team_a + wp_1st.prob_team_b) - 100.0) < 0.2
    assert wp_1st.projected_score > 110
    assert len(wp_1st.factor_contributions) >= 3

    wp_won = compute_win_probability("IND", "AUS", "Wankhede Stadium, Mumbai", 2, "IND", 190, 4, 110, target=190)
    assert wp_won.prob_team_a == 100.0
    assert wp_won.prob_team_b == 0.0

    wp_lost = compute_win_probability("IND", "AUS", "Wankhede Stadium, Mumbai", 2, "IND", 150, 10, 105, target=190)
    assert wp_lost.prob_team_a == 0.0
    assert wp_lost.prob_team_b == 100.0


def test_team_comparison_analytics():
    rep = compare_teams("IND", "AUS")
    assert len(rep.phase_table) == 3
    assert len(rep.radar_metrics) == 6
    for vals in rep.radar_metrics.values():
        assert 0.0 <= vals[0] <= 100.0
        assert 0.0 <= vals[1] <= 100.0
    assert len(rep.tactical_edges) >= 1


def test_ml_performance_predictor():
    predictor = PerformanceMLPredictor(random_state=42)
    sky = get_player_by_name("Suryakumar Yadav")
    bumrah = get_player_by_name("Jasprit Bumrah")
    venue = VENUES["Wankhede Stadium, Mumbai"]
    assert sky is not None and bumrah is not None

    bat_pred = predictor.predict_batter(sky, "AUS", venue)
    assert bat_pred.predicted_runs > 5.0
    assert bat_pred.predicted_sr > 80.0
    assert abs(sum(bat_pred.feature_importances.values()) - 100.0) < 1.5

    bowl_pred = predictor.predict_bowler(bumrah, "AUS", venue)
    assert bowl_pred.predicted_wickets > 0.0
    assert 4.0 <= bowl_pred.predicted_economy <= 13.0


def test_personalized_feed_recommender():
    user = UserProfile(
        favorite_teams=["PAK"],
        favorite_players=["Babar Azam", "Shaheen Afridi"],
        preferred_categories=["Player Form"],
        liked_ids=set(),
        bookmarked_ids=set(),
        muted_ids={"feed_01"},
    )
    ranked = rank_feed_items(user, active_match_teams=["ENG", "PAK"])
    assert all(r.item.item_id != "feed_01" for r in ranked)
    top_teams = ranked[0].item.teams
    assert "PAK" in top_teams


def test_ai_match_analyst_offline():
    m = create_default_live_matches()["ind_aus_wankhede"]
    res = analyze_match(m, "Why did win probability swing?")
    assert "Built-in Tactical Engine" in res["provider"]
    assert len(res["response"]) > 40


class _DummyResponse:
    def __init__(self, payload):
        self._payload = payload

    def raise_for_status(self):
        return None

    def json(self):
        return self._payload


def test_cricapi_live_sync_and_scorecard(monkeypatch):
    assert overs_to_balls(17.4) == 106
    assert overs_to_balls("20") == 120

    poll1_payload = {
        "status": "success",
        "info": {"hitsUsed": 4, "hitsLimit": 100},
        "data": [
            {
                "id": "m_101",
                "name": "Sri Lanka vs India, 2nd T20I",
                "matchType": "t20",
                "status": "India need 32 runs in 20 balls",
                "venue": "R. Premadasa Stadium, Colombo",
                "teams": ["Sri Lanka", "India"],
                "teamInfo": [
                    {"name": "Sri Lanka", "shortname": "SL"},
                    {"name": "India", "shortname": "IND"},
                ],
                "score": [
                    {"r": 176, "w": 6, "o": 20, "inning": "Sri Lanka Inning 1"},
                    {"r": 145, "w": 4, "o": 16.4, "inning": "India Inning 1"},
                ],
                "matchStarted": True,
                "matchEnded": False,
            }
        ],
    }

    monkeypatch.setattr("src.api.cricket_api.requests.get", lambda *a, **kw: _DummyResponse(poll1_payload))
    res1 = fetch_cricapi_matches("demo-key")
    assert res1.error is None
    assert "cricapi_m_101" in res1.matches
    m = res1.matches["cricapi_m_101"]
    assert m.team_a == "SL" and m.team_b == "IND"
    assert m.batting_team == "IND"
    assert m.innings == 2 and m.target == 177
    assert m.runs == 145 and m.wickets == 4 and m.balls_bowled == 100

    # Dynamic team/venue compatibility across all downstream engines
    wp = m.latest_win_prob()
    assert 0.0 <= wp.prob_team_a <= 100.0
    comp = compare_teams(m.team_a, m.team_b)
    assert comp.team_a.code == "SL"
    ai_res = analyze_match(m, "Why did win probability swing?")
    assert len(ai_res["response"]) > 30

    # Poll 2: score progresses, timeline & ball_log append
    poll2_payload = {
        "status": "success",
        "data": [
            {
                **poll1_payload["data"][0],
                "score": [
                    {"r": 176, "w": 6, "o": 20, "inning": "Sri Lanka Inning 1"},
                    {"r": 151, "w": 4, "o": 16.5, "inning": "India Inning 1"},
                ],
            }
        ],
    }
    monkeypatch.setattr("src.api.cricket_api.requests.get", lambda *a, **kw: _DummyResponse(poll2_payload))
    res2 = fetch_cricapi_matches("demo-key", previous_matches=res1.matches)
    m2 = res2.matches["cricapi_m_101"]
    assert m2.runs == 151
    assert len(m2.ball_log) == 1
    assert m2.ball_log[0].is_six is True

    # Scorecard enrichment
    sc_payload = {
        "status": "success",
        "data": {
            "scorecard": [
                {
                    "batting": [
                        {"batsman": {"name": "Suryakumar Yadav"}, "r": 54, "b": 28, "4s": 5, "6s": 3, "dismissal-text": "not out"},
                        {"batsman": {"name": "Hardik Pandya"}, "r": 21, "b": 11, "4s": 2, "6s": 1, "dismissal-text": "not out"},
                    ],
                    "bowling": [
                        {"bowler": {"name": "Wanindu Hasaranga"}, "o": "3.5", "r": 31, "w": 2},
                    ],
                }
            ]
        },
    }
    monkeypatch.setattr("src.api.cricket_api.requests.get", lambda *a, **kw: _DummyResponse(sc_payload))
    enrich_cricapi_scorecard(m2, "demo-key")
    assert m2.striker == "Suryakumar Yadav"
    assert m2.non_striker == "Hardik Pandya"
    assert m2.current_bowler == "Wanindu Hasaranga"
    assert m2.bowlers["Wanindu Hasaranga"].wickets == 2


def test_sportmonks_live_sync_and_missing_key(monkeypatch):
    missing = fetch_live_matches(api_key="", provider="cricapi")
    assert missing.error is not None

    sm_payload = {
        "data": [
            {
                "id": 9921,
                "type": "T20I",
                "status": "2nd Innings",
                "note": "Australia need 40 runs from 24 balls",
                "localteam": {"id": 1, "name": "England", "code": "ENG"},
                "visitorteam": {"id": 2, "name": "Australia", "code": "AUS"},
                "venue": {"name": "Edgbaston", "city": "Birmingham"},
                "runs": [
                    {"team_id": 1, "inning": 1, "score": 182, "wickets": 7, "overs": 20.0},
                    {"team_id": 2, "inning": 2, "score": 143, "wickets": 3, "overs": 16.0},
                ],
                "batting": [
                    {"team_id": 2, "active": True, "batsman": {"fullname": "Glenn Maxwell"}, "score": 48, "ball": 22, "four_x": 4, "six_x": 3},
                ],
                "bowling": [
                    {"active": True, "bowler": {"fullname": "Jofra Archer"}, "overs": 3.0, "runs": 24, "wickets": 1},
                ],
            }
        ]
    }
    monkeypatch.setattr("src.api.cricket_api.requests.get", lambda *a, **kw: _DummyResponse(sm_payload))
    res = fetch_sportmonks_matches("sm-token")
    assert res.error is None
    m = res.matches["sportmonks_9921"]
    assert m.source == "SPORTMONKS"
    assert m.batting_team == "AUS"
    assert m.target == 183
    assert m.striker == "Glenn Maxwell"
    assert m.current_bowler == "Jofra Archer"


def test_ipl_teams_ml_and_video_highlights(monkeypatch):
    ipl_codes = ["CSK", "MI", "RCB", "KKR", "SRH", "RR", "DC", "PBKS", "GT", "LSG"]
    for code in ipl_codes:
        assert code in TEAMS and TEAMS[code].league == "IPL"

    rep = compare_teams("CSK", "MI")
    assert rep.h2h_wins_a == 17 and rep.h2h_wins_b == 20

    predictor = PerformanceMLPredictor(random_state=42)
    kohli = get_player_by_name("Virat Kohli")
    pathirana = get_player_by_name("Matheesha Pathirana")
    assert kohli is not None and pathirana is not None
    bat_pred = predictor.predict_batter(kohli, "KKR", VENUES["M. Chinnaswamy Stadium, Bengaluru"])
    bowl_pred = predictor.predict_bowler(pathirana, "MI", VENUES["MA Chidambaram, Chennai"])
    assert bat_pred.predicted_runs > 10.0
    assert bowl_pred.predicted_wickets > 0.2

    # Video highlights helpers & YouTube RSS parsing
    assert extract_youtube_id("https://www.youtube.com/watch?v=Bz8h-_MwQIw") == "Bz8h-_MwQIw"
    assert extract_youtube_id("https://youtu.be/Bz8h-_MwQIw") == "Bz8h-_MwQIw"
    assert is_hls_url("https://example.com/live/match.m3u8?token=abc") is True

    sample_xml = """<?xml version="1.0" encoding="UTF-8"?>
    <feed xmlns:yt="http://www.youtube.com/xml/schemas/2015"
          xmlns:media="http://search.yahoo.com/mrss/"
          xmlns="http://www.w3.org/2005/Atom">
      <entry>
        <yt:videoId>shortVideo99</yt:videoId>
        <title>Quick Boundary #shorts</title>
        <link rel="alternate" href="https://www.youtube.com/shorts/shortVideo99"/>
        <published>2026-12-19T10:00:00+00:00</published>
        <media:group><media:description>Short vertical clip #shorts</media:description></media:group>
      </entry>
      <entry>
        <yt:videoId>dQw4w9WgXcQ</yt:videoId>
        <title>CSK vs MI Last-Over Thriller Highlights</title>
        <link rel="alternate" href="https://www.youtube.com/watch?v=dQw4w9WgXcQ"/>
        <published>2026-12-18T10:00:00+00:00</published>
        <media:group><media:description>Match highlights from Chepauk.</media:description></media:group>
      </entry>
    </feed>"""
    parsed = parse_youtube_rss(sample_xml, "Chennai Super Kings (IPL)", "IPL")
    assert len(parsed) == 1
    assert parsed[0].video_id == "dQw4w9WgXcQ"
    assert "/shorts/" not in parsed[0].url
    assert parsed[0].league == "IPL"

    class _TextResp:
        text = sample_xml
        def raise_for_status(self):
            return None

    monkeypatch.setattr("src.media.video_highlights.requests.get", lambda *a, **kw: _TextResp())
    vids, err = fetch_cricket_highlights(league_filter="IPL", search_query="Chepauk")
    assert err is None and len(vids) >= 1

    # Key moments extraction from simulated IPL match
    csk_mi = create_default_live_matches()["csk_mi_chepauk"]
    moments = extract_key_moments(csk_mi)
    assert isinstance(moments, list) and len(moments) >= 1


def test_user_auth_signup_login_and_tournament(tmp_path):
    db_file = tmp_path / "test_users.db"
    log_file = tmp_path / "signups_log.txt"

    ok_bad, _ = create_user("A", "invalid-email", "123", db_path=db_file, log_path=log_file)
    assert not ok_bad

    ok, msg = create_user("Harshith", "harshith@cricket.com", "secret123", db_path=db_file, log_path=log_file)
    assert ok, msg
    assert log_file.exists() and "harshith@cricket.com" in log_file.read_text(encoding="utf-8")

    signups = get_recent_signups(db_path=db_file)
    assert len(signups) == 1
    assert "Harshith" in signups[0].notification_message

    ok_dup, _ = create_user("Harshith", "harshith@cricket.com", "secret123", db_path=db_file, log_path=log_file)
    assert not ok_dup

    bad_user, _ = authenticate_user("harshith@cricket.com", "wrongpass", db_path=db_file)
    assert bad_user is None

    user, _ = authenticate_user("harshith@cricket.com", "secret123", db_path=db_file)
    assert user is not None
    assert user.name == "Harshith"

    update_user_tournament("harshith@cricket.com", "IPL T20", db_path=db_file)
    user2, _ = authenticate_user("harshith@cricket.com", "secret123", db_path=db_file)
    assert user2 is not None and user2.preferred_tournament == "IPL T20"


def test_completed_old_matches():
    old = create_completed_matches()
    assert len(old) >= 3
    for m in old.values():
        assert m.status == "COMPLETED"
        assert m.result_text != ""


def test_theme_tokens_and_css():
    light_tok = get_theme_tokens("Light")
    dark_tok = get_theme_tokens("Dark")
    assert light_tok["plotly_template"] == "plotly_white"
    assert dark_tok["plotly_template"] == "plotly_dark"
    assert readable_team_color("#F9CD05", "Light") != "#F9CD05"
    assert "<style>" in build_theme_css("Light")
    assert "<style>" in build_theme_css("Dark")


def test_cricketverse_hub_live_streams_and_prefs(tmp_path):
    from src.auth.user_store import get_user_preferences, is_owner_account, issue_session_token, save_user_preferences, verify_session_token
    from src.data.cricket_data import get_ipl_hub_data, get_player_career_profile, get_world_cup_hub_data
    from src.media.video_highlights import classify_video_meta, parse_youtube_live_search, VideoHighlight
    from src.simulator.live_engine import create_upcoming_matches
    from src.ui.theme import render_cricketverse_html

    ipl = get_ipl_hub_data()
    assert len(ipl["points_table"]) == 10 and len(ipl["teams"]) == 10
    assert len(ipl["orange_cap"]) >= 5 and len(ipl["purple_cap"]) >= 5

    wc = get_world_cup_hub_data()
    assert any(e["key"] == "qualifier_playoff" for e in wc["editions"])
    assert "CAN" in wc["squads"] and "UGA" in wc["squads"]

    career = get_player_career_profile("ind_sky")
    assert career is not None and len(career["formats"]) == 4

    upcoming = create_upcoming_matches()
    assert len(upcoming) >= 3 and all(m.status == "UPCOMING" for m in upcoming.values())

    sample_live_html = '<script>var ytInitialData = {"contents":[{"videoRenderer":{"videoId":"abc12345678","title":{"runs":[{"text":"Canada vs Uganda LIVE Cricket World Cup Playoff"}]},"ownerText":{"runs":[{"text":"ICC Live"}]}}},{"videoRenderer":{"videoId":"news9999999","title":{"runs":[{"text":"India Breaking News LIVE"}]},"ownerText":{"runs":[{"text":"News18 India"}]}}}]};</script>'
    streams = parse_youtube_live_search(sample_live_html, league="INTL", limit=5, extra_terms=["India"])
    assert len(streams) == 1 and streams[0].video_id == "abc12345678"

    meta = classify_video_meta(VideoHighlight("v1", "Best Sixes of IPL", "MI", "IPL", "2026-12-20", "https://youtube.com/watch?v=v1", ""))
    assert meta["category"] == "Best sixes"

    db_file = tmp_path / "prefs.db"
    create_user("Sam", "sam@cv.com", "secret123", db_path=db_file, log_path=tmp_path / "log.txt")
    create_user("Guest", "guest@cv.com", "secret123", db_path=db_file, log_path=tmp_path / "log.txt")
    assert is_owner_account("sam@cv.com", db_path=db_file) is True
    assert is_owner_account("guest@cv.com", db_path=db_file) is False
    saved = save_user_preferences("sam@cv.com", {"fav_teams": ["IND", "CSK"], "theme": "Light"}, db_path=db_file)
    assert saved["theme"] == "Light"
    loaded = get_user_preferences("sam@cv.com", db_path=db_file)
    assert loaded["fav_teams"] == ["IND", "CSK"] and loaded["theme"] == "Light"

    tok = issue_session_token("sam@cv.com")
    u = verify_session_token(tok, db_path=db_file)
    assert u is not None and u.email == "sam@cv.com"

    html = render_cricketverse_html("https://cricketverse.example.com", "gv_token_123")
    assert "CRICKET" in html and "/ws/live" in html
    assert 'name="google-site-verification" content="gv_token_123"' in html
    assert 'rel="canonical" href="https://cricketverse.example.com/"' in html

    from app import HUB
    serialized = HUB.serialized_matches()
    assert "wc_playoff_can_uga" in serialized
    assert serialized["eng_pak_lords"]["rrr"] == 0.0
