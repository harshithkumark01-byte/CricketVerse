"""Team Comparison Analytics Engine for T20 Cricket."""

from dataclasses import dataclass
from typing import Dict, List, Tuple

from src.data.cricket_data import HEAD_TO_HEAD, PLAYERS, PlayerProfile, TeamProfile, get_team_profile


@dataclass
class TeamComparisonReport:
    team_a: TeamProfile
    team_b: TeamProfile
    h2h_wins_a: int
    h2h_wins_b: int
    phase_table: List[Dict[str, object]]
    radar_metrics: Dict[str, Tuple[float, float]]  # metric -> (norm_a 0..100, norm_b 0..100)
    top_batters_a: List[PlayerProfile]
    top_batters_b: List[PlayerProfile]
    top_bowlers_a: List[PlayerProfile]
    top_bowlers_b: List[PlayerProfile]
    tactical_edges: List[str]


def compare_teams(team_a_code: str, team_b_code: str) -> TeamComparisonReport:
    """Produce a comprehensive analytical comparison between two T20 teams."""
    a = get_team_profile(team_a_code)
    b = get_team_profile(team_b_code)

    if team_a_code == team_b_code:
        h2h_a, h2h_b = 0, 0
    else:
        h2h_a, h2h_b = HEAD_TO_HEAD.get(team_a_code, {}).get(team_b_code, (10, 10))

    phase_table = [
        {
            "Phase": "Powerplay (Ov 1-6)",
            f"{a.code} Bat RR": a.powerplay_rr,
            f"{b.code} Bat RR": b.powerplay_rr,
            f"{a.code} Bowl Econ": a.powerplay_econ,
            f"{b.code} Bowl Econ": b.powerplay_econ,
        },
        {
            "Phase": "Middle (Ov 7-15)",
            f"{a.code} Bat RR": a.middle_rr,
            f"{b.code} Bat RR": b.middle_rr,
            f"{a.code} Bowl Econ": a.middle_econ,
            f"{b.code} Bowl Econ": b.middle_econ,
        },
        {
            "Phase": "Death (Ov 16-20)",
            f"{a.code} Bat RR": a.death_rr,
            f"{b.code} Bat RR": b.death_rr,
            f"{a.code} Bowl Econ": a.death_econ,
            f"{b.code} Bowl Econ": b.death_econ,
        },
    ]

    # Normalized 0..100 scores for radar chart
    def norm_rr(rr: float, lo: float = 7.0, hi: float = 12.0) -> float:
        return round(max(20.0, min(100.0, ((rr - lo) / (hi - lo)) * 80.0 + 20.0)), 1)

    def norm_econ(econ: float, lo: float = 6.5, hi: float = 10.5) -> float:
        # Lower economy is better
        return round(max(20.0, min(100.0, ((hi - econ) / (hi - lo)) * 80.0 + 20.0)), 1)

    radar_metrics = {
        "Powerplay Firepower": (norm_rr(a.powerplay_rr, 7.5, 10.0), norm_rr(b.powerplay_rr, 7.5, 10.0)),
        "Middle-Over Control": (norm_rr(a.middle_rr, 7.0, 9.0), norm_rr(b.middle_rr, 7.0, 9.0)),
        "Death Hitting": (norm_rr(a.death_rr, 9.5, 12.0), norm_rr(b.death_rr, 9.5, 12.0)),
        "Bowling Economy": (
            norm_econ((a.powerplay_econ + a.middle_econ + a.death_econ) / 3.0, 7.2, 9.2),
            norm_econ((b.powerplay_econ + b.middle_econ + b.death_econ) / 3.0, 7.2, 9.2),
        ),
        "vs Spin SR": (norm_rr(a.vs_spin_sr, 125.0, 155.0), norm_rr(b.vs_spin_sr, 125.0, 155.0)),
        "Chase Mastery": (round(a.chase_win_pct, 1), round(b.chase_win_pct, 1)),
    }

    roster_a = [p for p in PLAYERS if p.team == a.code]
    roster_b = [p for p in PLAYERS if p.team == b.code]

    top_batters_a = sorted([p for p in roster_a if p.bat_avg > 15], key=lambda p: p.bat_avg * p.strike_rate, reverse=True)[:3]
    top_batters_b = sorted([p for p in roster_b if p.bat_avg > 15], key=lambda p: p.bat_avg * p.strike_rate, reverse=True)[:3]
    top_bowlers_a = sorted([p for p in roster_a if p.wickets_per_match >= 0.4], key=lambda p: p.wickets_per_match / max(p.bowl_econ, 5.0), reverse=True)[:3]
    top_bowlers_b = sorted([p for p in roster_b if p.wickets_per_match >= 0.4], key=lambda p: p.wickets_per_match / max(p.bowl_econ, 5.0), reverse=True)[:3]

    edges: List[str] = []
    if abs(a.powerplay_rr - b.powerplay_rr) >= 0.25:
        leader = a if a.powerplay_rr > b.powerplay_rr else b
        edges.append(f"Powerplay Edge -> {leader.name} ({leader.powerplay_rr:.2f} vs {(b if leader == a else a).powerplay_rr:.2f} RR)")
    if abs(a.vs_spin_sr - b.vs_spin_sr) >= 3.0:
        leader = a if a.vs_spin_sr > b.vs_spin_sr else b
        edges.append(f"Spin Matchup Edge -> {leader.name} strikes at {leader.vs_spin_sr:.1f} vs spin")
    if abs(a.death_econ - b.death_econ) >= 0.25:
        leader = a if a.death_econ < b.death_econ else b
        edges.append(f"Death Bowling Edge -> {leader.name} concedes {leader.death_econ:.2f} RPO in overs 16-20")
    if abs(a.chase_win_pct - b.chase_win_pct) >= 3.0:
        leader = a if a.chase_win_pct > b.chase_win_pct else b
        edges.append(f"Chasing Edge -> {leader.name} wins {leader.chase_win_pct:.1f}% of chases")
    if not edges:
        edges.append(f"Evenly Matched — {a.name} and {b.name} sit within 3% across major phase indicators.")

    return TeamComparisonReport(
        team_a=a,
        team_b=b,
        h2h_wins_a=h2h_a,
        h2h_wins_b=h2h_b,
        phase_table=phase_table,
        radar_metrics=radar_metrics,
        top_batters_a=top_batters_a,
        top_batters_b=top_batters_b,
        top_bowlers_a=top_bowlers_a,
        top_bowlers_b=top_bowlers_b,
        tactical_edges=edges,
    )
