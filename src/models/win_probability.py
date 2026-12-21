"""Statistical Live Win Probability Engine for T20 Cricket.

Uses a DLS-inspired resource curve combined with a calibrated logistic state-space
model to estimate real-time win probabilities, projected totals, confidence bands,
and factor attributions for both 1st and 2nd innings.
"""

from dataclasses import dataclass
from typing import Dict, Tuple
import math

from src.data.cricket_data import TeamProfile, VenueProfile, get_team_profile, get_venue_profile


@dataclass
class WinProbResult:
    prob_team_a: float  # 0..100
    prob_team_b: float  # 0..100
    projected_score: float
    current_rr: float
    required_rr: float | None
    pressure_index: float  # 0..100
    uncertainty_band: float  # +/- percentage points (1-sigma)
    factor_contributions: Dict[str, float]  # log-odds / percentage point drivers


def remaining_resources(balls_remaining: int, wickets_lost: int, max_overs: int = 20) -> float:
    """Estimate fraction of batting resources remaining (0.0 to 1.0).

    Follows a smooth DLS-style exponential saturation curve calibrated for limited-overs cricket.
    """
    if balls_remaining <= 0 or wickets_lost >= 10:
        return 0.0
    wickets_in_hand = 10 - wickets_lost
    overs_rem = balls_remaining / 6.0
    total_overs = max(1.0, float(max_overs))
    # Smooth resource approximation scaled to match length
    wicket_factor = (wickets_in_hand / 10.0) ** 0.72
    decay = 0.095 * (20.0 / total_overs)
    over_factor = (1.0 - math.exp(-decay * overs_rem)) / (1.0 - math.exp(-decay * total_overs))
    return max(0.0, min(1.0, wicket_factor * over_factor))


def _sigmoid(x: float) -> float:
    x = max(-20.0, min(20.0, x))
    return 1.0 / (1.0 + math.exp(-x))


def _team_strength_logit(batting: TeamProfile, bowling: TeamProfile) -> float:
    """Prior log-odds edge for batting team over bowling team based on rating & win%."""
    win_diff = (batting.win_pct_last_12m - bowling.win_pct_last_12m) / 100.0
    rank_diff = (bowling.icc_rank - batting.icc_rank) * 0.04
    return 1.4 * win_diff + rank_diff


def compute_win_probability(
    team_a_code: str,
    team_b_code: str,
    venue_name: str,
    innings: int,
    batting_team_code: str,
    runs: int,
    wickets: int,
    balls_bowled: int,
    target: int | None = None,
    max_overs: int = 20,
) -> WinProbResult:
    """Compute statistical live win probability for Team A and Team B."""
    team_a = get_team_profile(team_a_code)
    team_b = get_team_profile(team_b_code)
    batting = get_team_profile(batting_team_code)
    bowling_code = team_b_code if batting_team_code == team_a_code else team_a_code
    bowling = get_team_profile(bowling_code)
    venue: VenueProfile = get_venue_profile(venue_name)

    total_overs = max(1, int(max_overs))
    max_balls = total_overs * 6
    par_scale = (total_overs / 20.0) ** 0.85
    scaled_par = venue.par_score * par_scale

    balls_bowled = max(0, min(max_balls, balls_bowled))
    wickets = max(0, min(10, wickets))
    balls_remaining = max_balls - balls_bowled
    overs_bowled = balls_bowled / 6.0
    current_rr = (runs / overs_bowled) if overs_bowled > 0 else 0.0

    # Prior team strength (always computed from batting perspective first)
    prior_logit = _team_strength_logit(batting, bowling)
    res_rem = remaining_resources(balls_remaining, wickets, max_overs=total_overs)

    if innings == 1:
        # Blend pre-match expected score with live run-rate projection
        prematch_expected = (
            0.55 * scaled_par
            + 0.45 * (batting.avg_first_innings * par_scale)
            - 0.25 * (bowling.icc_rank - 3.5) * -1.8
        )
        # Remaining expected runs depend on remaining resources and current momentum
        momentum_rr = (0.65 * current_rr + 0.35 * (prematch_expected / total_overs)) if balls_bowled >= 12 else (prematch_expected / total_overs)
        expected_rem_runs = res_rem * max(130.0 * par_scale, momentum_rr * total_overs)
        projected_score = runs + expected_rem_runs if balls_remaining > 0 and wickets < 10 else float(runs)

        # Venue adjusted par considering chase bias
        venue_chase_bias_logit = (50.0 - venue.chase_win_pct) * 0.015
        score_surplus = projected_score - scaled_par

        # Certainty grows with overs bowled
        progress = balls_bowled / float(max_balls)
        surplus_weight = 0.028 + 0.032 * progress
        score_logit = surplus_weight * score_surplus
        wicket_logit = (2.5 - wickets) * 0.08 * (1.0 - 0.5 * progress)

        total_logit = prior_logit * (1.0 - 0.55 * progress) + score_logit + wicket_logit + venue_chase_bias_logit
        prob_batting = _sigmoid(total_logit) * 100.0

        uncertainty = max(2.5, 13.5 * (1.0 - 0.65 * progress))
        pressure_index = min(100.0, max(5.0, 35.0 + wickets * 6.5 - score_surplus * 0.6))

        factors = {
            "Projected Score vs Par": round(score_logit * 14.0, 1),
            "Wickets in Hand": round(wicket_logit * 14.0, 1),
            "Team Strength Prior": round(prior_logit * (1.0 - 0.55 * progress) * 14.0, 1),
            "Venue Chase Bias": round(venue_chase_bias_logit * 14.0, 1),
        }
        req_rr = None

    else:
        # 2nd innings chase model
        target_val = target if target is not None else int(round(scaled_par)) + 1
        runs_needed = max(0, target_val - runs)
        req_rr = (runs_needed / (balls_remaining / 6.0)) if balls_remaining > 0 else (0.0 if runs_needed == 0 else 99.9)
        projected_score = float(runs + res_rem * max(130.0 * par_scale, current_rr * total_overs if balls_bowled >= 12 else target_val))

        # Terminal states
        if runs >= target_val:
            prob_batting = 100.0
            uncertainty = 0.0
            pressure_index = 0.0
            factors = {"Target Reached": 100.0}
        elif balls_remaining == 0 or wickets >= 10:
            if runs == target_val - 1:
                prob_batting = 50.0  # Super Over tie
            else:
                prob_batting = 0.0
            uncertainty = 0.0
            pressure_index = 100.0
            factors = {"Innings Complete": -100.0}
        else:
            # Expected runs batting team can still score from current state
            chase_capability = 1.0 + (batting.chase_win_pct - 62.0) * 0.003
            par_expected_rem = res_rem * scaled_par * chase_capability
            # Momentum blend when at least 3 overs bowled
            if balls_bowled >= 18:
                live_pace_rem = res_rem * (0.45 * (current_rr * total_overs) + 0.55 * scaled_par)
                expected_rem = 0.5 * par_expected_rem + 0.5 * live_pace_rem
            else:
                expected_rem = par_expected_rem

            run_margin_expected = expected_rem - runs_needed
            progress = balls_bowled / float(max_balls)

            # Key logistic components
            margin_logit = (0.055 + 0.075 * progress) * run_margin_expected
            rrr_diff = req_rr - (scaled_par / total_overs)
            rrr_logit = -0.22 * rrr_diff * (0.6 + 0.4 * progress)
            wicket_cushion = ((10 - wickets) - 5.0 * (balls_remaining / float(max_balls))) * 0.16
            venue_logit = (venue.chase_win_pct - 50.0) * 0.015
            prior_weight = 1.0 - 0.75 * progress

            total_logit = (
                margin_logit
                + 0.45 * rrr_logit
                + wicket_cushion
                + venue_logit
                + prior_logit * prior_weight
            )
            prob_batting = _sigmoid(total_logit) * 100.0
            uncertainty = max(1.5, 11.0 * (1.0 - 0.75 * progress))

            # Pressure index 0-100
            raw_pressure = 25.0 + max(-20.0, rrr_diff * 7.5) + wickets * 5.2 - (balls_remaining / 120.0) * 10.0
            pressure_index = round(max(0.0, min(100.0, raw_pressure)), 1)

            factors = {
                "Expected Margin vs Target": round(margin_logit * 14.0, 1),
                "Required Run Rate Pressure": round(0.45 * rrr_logit * 14.0, 1),
                "Wickets Resource Cushion": round(wicket_cushion * 14.0, 1),
                "Team & Venue Prior": round((prior_logit * prior_weight + venue_logit) * 14.0, 1),
            }

    if batting_team_code == team_a_code:
        prob_a = round(prob_batting, 1)
        prob_b = round(100.0 - prob_a, 1)
    else:
        prob_b = round(prob_batting, 1)
        prob_a = round(100.0 - prob_b, 1)

    return WinProbResult(
        prob_team_a=prob_a,
        prob_team_b=prob_b,
        projected_score=round(projected_score, 0),
        current_rr=round(current_rr, 2),
        required_rr=round(req_rr, 2) if req_rr is not None else None,
        pressure_index=round(pressure_index, 1),
        uncertainty_band=round(uncertainty, 1),
        factor_contributions=factors,
    )
