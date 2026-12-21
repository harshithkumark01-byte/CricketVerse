"""AI Match Analyst combining optional LLM integration (Gemini/OpenAI) with
a context-grounded tactical cricket reasoning engine fallback.
"""

import os
from typing import Dict, List, Optional

from src.data.cricket_data import get_team_profile, get_venue_profile
from src.simulator.live_engine import MatchState


def _build_match_context(match: MatchState) -> str:
    wp = match.latest_win_prob()
    venue = get_venue_profile(match.venue_name)
    bat_team = get_team_profile(match.batting_team)
    bowl_team = get_team_profile(match.bowling_team)
    team_a = get_team_profile(match.team_a)
    team_b = get_team_profile(match.team_b)

    striker_line = match.batters.get(match.striker)
    non_striker_line = match.batters.get(match.non_striker)
    bowler_line = match.bowlers.get(match.current_bowler)

    recent_balls = " ".join(match.last_6_balls) if match.last_6_balls else "N/A"
    max_balls = max(6, match.max_overs * 6)
    lines = [
        f"Match: {match.title} ({match.match_format}, Source: {match.source}) at {match.venue_name} (Pitch: {venue.pitch_type}, Par: {venue.par_score})",
        f"Innings: {match.innings} | Batting: {bat_team.name} {match.runs}/{match.wickets} ({match.overs_str}/{match.max_overs} ov)",
        f"Current Run Rate: {wp.current_rr:.2f} | Projected Score: {int(wp.projected_score)}",
    ]
    if match.api_status_note:
        lines.append(f"Official Status Note: {match.api_status_note}")
    if match.innings == 2 and match.target is not None:
        runs_needed = max(0, match.target - match.runs)
        balls_rem = max(0, max_balls - match.balls_bowled)
        lines.append(f"Target: {match.target} | Needs {runs_needed} off {balls_rem} balls | Req RR: {wp.required_rr}")
    lines.append(
        f"Live Win Probability: {team_a.name} {wp.prob_team_a:.1f}% vs {team_b.name} {wp.prob_team_b:.1f}% | Pressure Index: {wp.pressure_index:.0f}/100"
    )
    if striker_line and non_striker_line:
        lines.append(
            f"Batters: {striker_line.name}* {striker_line.runs}({striker_line.balls}, SR {striker_line.strike_rate}) & {non_striker_line.name} {non_striker_line.runs}({non_striker_line.balls})"
        )
    if bowler_line:
        lines.append(
            f"Current Bowler ({bowl_team.code}): {bowler_line.name} {bowler_line.overs_str}-{bowler_line.runs}-{bowler_line.wickets} (Econ {bowler_line.economy})"
        )
    lines.append(f"Partnership: {match.partnership_runs}({match.partnership_balls}) | Last 6 balls: {recent_balls}")
    lines.append(f"Key Win Prob Drivers: {wp.factor_contributions}")
    return "\n".join(lines)


def _offline_tactical_analyst(match: MatchState, question: str) -> str:
    """Grounded tactical cricket analyst that synthesizes live state, win-prob drivers, and matchups."""
    wp = match.latest_win_prob()
    venue = get_venue_profile(match.venue_name)
    bat = get_team_profile(match.batting_team)
    bowl = get_team_profile(match.bowling_team)
    q_lower = question.lower()

    striker = match.batters.get(match.striker)
    bowler = match.bowlers.get(match.current_bowler)
    max_balls = max(6, match.max_overs * 6)
    balls_rem = max(0, max_balls - match.balls_bowled)
    over_num = match.balls_bowled // 6
    phase = "Powerplay" if over_num < 6 else ("Middle Overs" if over_num < int(match.max_overs * 0.75) else "Death Overs")

    # Find best death/next bowler in bowling pool
    best_bowler = min(
        match.bowlers.values(),
        key=lambda b: (b.economy if b.balls > 0 else 7.5) - b.wickets * 0.8,
        default=bowler,
    )

    # Leading win prob team
    fav_code = match.team_a if wp.prob_team_a >= wp.prob_team_b else match.team_b
    fav_prob = max(wp.prob_team_a, wp.prob_team_b)
    fav_name = get_team_profile(fav_code).name

    if "swing" in q_lower or "prob" in q_lower or "why" in q_lower:
        top_factor = max(wp.factor_contributions.items(), key=lambda kv: abs(kv[1]))
        recent_wkts = sum(1 for b in match.ball_log[:6] if b.is_wicket)
        recent_boundaries = sum(1 for b in match.ball_log[:6] if b.is_four or b.is_six)
        momentum_note = (
            f"A recent wicket spike ({recent_wkts} wicket(s) in the last 6 balls) tightened the innings."
            if recent_wkts > 0
            else f"{recent_boundaries} boundary/boundaries in the last 6 balls kept batting momentum alive."
        )
        if match.innings == 2 and match.target:
            runs_needed = max(0, match.target - match.runs)
            return (
                f"**Win Probability Breakdown ({fav_name} {fav_prob:.1f}%)**\n\n"
                f"- **Primary Statistical Driver:** `{top_factor[0]}` ({top_factor[1]:+.1f} pts impact). "
                f"{bat.name} need **{runs_needed} runs off {balls_rem} balls** (RRR **{wp.required_rr:.2f}** vs current **{wp.current_rr:.2f}**).\n"
                f"- **Recent Momentum:** {momentum_note}\n"
                f"- **Resource Balance:** With **{10 - match.wickets} wickets in hand** on a *{venue.pitch_type}* surface (par {venue.par_score}), "
                f"the Pressure Index sits at **{wp.pressure_index:.0f}/100**."
            )
        return (
            f"**Win Probability Breakdown ({fav_name} {fav_prob:.1f}%)**\n\n"
            f"- **Primary Statistical Driver:** `{top_factor[0]}` ({top_factor[1]:+.1f} pts impact).\n"
            f"- **Projected Trajectory:** {bat.name} are projecting **{int(wp.projected_score)}** against a {venue.name} par of **{venue.par_score}**.\n"
            f"- **Recent Momentum:** {momentum_note} Current partnership is **{match.partnership_runs}({match.partnership_balls})**."
        )

    if "bowl" in q_lower or "matchup" in q_lower or "next over" in q_lower:
        surface_plan = (
            "hard-length pace & cutters into the pitch"
            if venue.pace_assist >= venue.spin_assist
            else "flighted wrist/finger spin attacking the stumps"
        )
        return (
            f"**Bowling & Matchup Recommendation ({phase})**\n\n"
            f"- **Turn to:** **{best_bowler.name if best_bowler else match.current_bowler}** "
            f"({best_bowler.overs_str}-{best_bowler.runs}-{best_bowler.wickets}, Econ {best_bowler.economy}).\n"
            f"- **Target Batter:** {striker.name if striker else match.striker} is at **{striker.runs}({striker.balls})** "
            f"(SR {striker.strike_rate if striker else 0}).\n"
            f"- **Tactical Plan at {venue.city}:** Use {surface_plan}. Given {bat.name}'s {phase.lower()} scoring rate, "
            f"stringing two dot balls raises the Pressure Index above {min(99, int(wp.pressure_index + 8))}/100."
        )

    if "strategy" in q_lower or "chase" in q_lower or "plan" in q_lower or "bat" in q_lower:
        if match.innings == 2 and match.target:
            runs_needed = max(0, match.target - match.runs)
            boundary_target = max(1, round(runs_needed / 12))
            return (
                f"**{bat.name} Chase Blueprint ({runs_needed} off {balls_rem} balls)**\n\n"
                f"- **Tempo Check:** Required rate is **{wp.required_rr:.2f}** vs current **{wp.current_rr:.2f}**. "
                f"Aim for at least **{boundary_target}+ boundaries** over the next 2 overs while keeping {striker.name if striker else 'the set batter'} on strike.\n"
                f"- **Wicket Preservation:** With **{10 - match.wickets} wickets** left, avoid low-percentage slogs against {bowl.name}'s best strike bowler ({best_bowler.name if best_bowler else match.current_bowler}).\n"
                f"- **Win Window:** Reaching within 18 runs of the target entering the final 2 overs swings {bat.name}'s win probability above 65%."
            )
        return (
            f"**{bat.name} 1st-Innings Pacing Plan ({phase})**\n\n"
            f"- **Target Zone:** Projected score is **{int(wp.projected_score)}** (Venue par: **{venue.par_score}**). "
            f"Pushing {bat.death_rr:.1f} RPO in the death overs will carry {bat.name} past **{venue.par_score + 12}**.\n"
            f"- **Platform:** Preserve wickets through over 15 with **{10 - match.wickets}** currently in hand."
        )

    # General tactical brief / open-ended question
    return (
        f"**AI Tactical Read — {match.title} ({match.overs_str} ov)**\n\n"
        f"- **Match State:** {bat.name} are **{match.runs}/{match.wickets}** (CRR **{wp.current_rr:.2f}**). "
        f"{fav_name} hold a **{fav_prob:.1f}%** win probability (±{wp.uncertainty_band:.1f}%).\n"
        f"- **Key Battle:** {striker.name if striker else match.striker} ({striker.runs if striker else 0} off {striker.balls if striker else 0}) "
        f"vs {bowler.name if bowler else match.current_bowler} (Econ {bowler.economy if bowler else 0}).\n"
        f"- **Pitch & Pressure:** {venue.name} plays *{venue.pitch_type}* (par {venue.par_score}); "
        f"current Pressure Index is **{wp.pressure_index:.0f}/100**."
    )


def analyze_match(
    match: MatchState,
    question: str,
    gemini_api_key: Optional[str] = None,
    openai_api_key: Optional[str] = None,
    use_llm: bool = True,
) -> Dict[str, str]:
    """Answer a user question or generate a tactical brief for the active match.

    Uses Gemini API or OpenAI API when an API key is supplied and `use_llm=True`;
    otherwise uses the built-in context-grounded tactical cricket engine.
    """
    if not use_llm:
        return {
            "response": _offline_tactical_analyst(match, question),
            "provider": "Built-in Tactical Engine (Instant Brief)",
        }
    context = _build_match_context(match)
    prompt = (
        "You are an elite T20 Cricket AI Match Analyst on a live broadcast desk. "
        "Be concise, tactical, data-backed, and cite exact numbers from the live match state below.\n\n"
        f"LIVE MATCH TELEMETRY:\n{context}\n\n"
        f"USER QUESTION: {question}"
    )

    g_key = (gemini_api_key or os.getenv("GEMINI_API_KEY") or "").strip()
    o_key = (openai_api_key or os.getenv("OPENAI_API_KEY") or "").strip()

    if g_key:
        try:
            from google import genai

            client = genai.Client(api_key=g_key)
            last_exc: Optional[Exception] = None
            for model_name in ("gemini-3.7-flash", "gemini-3.5-flash", "gemini-3.1-flash-lite", "gemini-2.5-flash"):
                try:
                    resp = client.models.generate_content(model=model_name, contents=prompt)
                    text = getattr(resp, "text", None)
                    if text:
                        return {"response": text.strip(), "provider": f"{model_name} (Live LLM)"}
                except Exception as model_exc:
                    last_exc = model_exc
                    continue
            if last_exc:
                raise last_exc
        except Exception as exc:
            fallback = _offline_tactical_analyst(match, question)
            return {
                "response": f"{fallback}\n\n> *Note: Gemini API call fell back to built-in analyst ({exc}).*",
                "provider": "Built-in Tactical Engine (Fallback)",
            }

    if o_key:
        try:
            import requests

            r = requests.post(
                "https://api.openai.com/v1/chat/completions",
                headers={"Authorization": f"Bearer {o_key}", "Content-Type": "application/json"},
                json={
                    "model": "gpt-4o-mini",
                    "messages": [{"role": "user", "content": prompt}],
                    "temperature": 0.4,
                    "max_tokens": 350,
                },
                timeout=15,
            )
            r.raise_for_status()
            text = r.json()["choices"][0]["message"]["content"]
            return {"response": text.strip(), "provider": "OpenAI GPT-4o-mini (Live LLM)"}
        except Exception as exc:
            fallback = _offline_tactical_analyst(match, question)
            return {
                "response": f"{fallback}\n\n> *Note: OpenAI API call fell back to built-in analyst ({exc}).*",
                "provider": "Built-in Tactical Engine (Fallback)",
            }

    return {
        "response": _offline_tactical_analyst(match, question),
        "provider": "Built-in Tactical Engine (Offline Ready)",
    }
