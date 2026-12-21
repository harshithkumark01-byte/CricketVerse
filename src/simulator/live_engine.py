"""Ball-by-ball T20 Cricket Match Simulator with live win-probability tracking."""

from dataclasses import dataclass, field
from typing import Dict, List, Optional
import random

from src.data.cricket_data import (
    PLAYERS,
    PlayerProfile,
    get_players_by_team,
    get_team_profile,
    get_venue_profile,
)
from src.models.win_probability import WinProbResult, compute_win_probability


@dataclass
class BatterLine:
    name: str
    runs: int = 0
    balls: int = 0
    fours: int = 0
    sixes: int = 0
    out: bool = False
    dismissal: str = "not out"

    @property
    def strike_rate(self) -> float:
        return round((self.runs / self.balls) * 100.0, 1) if self.balls > 0 else 0.0


@dataclass
class BowlerLine:
    name: str
    balls: int = 0
    runs: int = 0
    wickets: int = 0

    @property
    def overs_str(self) -> str:
        return f"{self.balls // 6}.{self.balls % 6}"

    @property
    def economy(self) -> float:
        return round((self.runs / (self.balls / 6.0)), 2) if self.balls > 0 else 0.0


@dataclass
class BallEvent:
    innings: int
    over_ball: str
    batting_team: str
    batter: str
    bowler: str
    runs: int
    is_wicket: bool
    is_four: bool
    is_six: bool
    commentary: str
    win_prob_a: float
    win_prob_b: float
    is_extra: bool = False


@dataclass
class OverSnapshot:
    innings: int
    over: int
    batting_team: str
    runs_in_over: int
    wickets_in_over: int
    cumulative_runs: int
    cumulative_wickets: int
    run_rate: float
    win_prob_a: float
    win_prob_b: float


@dataclass
class MatchState:
    match_id: str
    title: str
    team_a: str
    team_b: str
    venue_name: str
    innings: int
    batting_team: str
    bowling_team: str
    runs: int = 0
    wickets: int = 0
    balls_bowled: int = 0
    target: Optional[int] = None
    first_innings_score: Optional[int] = None
    first_innings_wickets: Optional[int] = None
    first_innings_overs: Optional[str] = None
    first_innings_team: Optional[str] = None
    status: str = "LIVE"
    result_text: str = ""
    striker: str = ""
    non_striker: str = ""
    current_bowler: str = ""
    partnership_runs: int = 0
    partnership_balls: int = 0
    last_6_balls: List[str] = field(default_factory=list)
    batters: Dict[str, BatterLine] = field(default_factory=dict)
    bowlers: Dict[str, BowlerLine] = field(default_factory=dict)
    over_history: List[OverSnapshot] = field(default_factory=list)
    ball_log: List[BallEvent] = field(default_factory=list)
    max_overs: int = 20
    match_format: str = "T20"
    league: str = "INTL"  # INTL or IPL
    source: str = "SIMULATOR"  # SIMULATOR, CRICAPI, SPORTMONKS
    api_status_note: str = ""
    external_match_id: Optional[str] = None
    extras_runs: int = 0
    wides: int = 0
    no_balls: int = 0
    fall_of_wickets: List[str] = field(default_factory=list)
    _lineup: List[str] = field(default_factory=list)
    _bowling_pool: List[str] = field(default_factory=list)
    _next_batter_idx: int = 2
    _current_over_runs: int = 0
    _current_over_wickets: int = 0
    _rng_seed: int = 42

    @property
    def overs_str(self) -> str:
        return f"{self.balls_bowled // 6}.{self.balls_bowled % 6}"

    def latest_win_prob(self) -> WinProbResult:
        return compute_win_probability(
            team_a_code=self.team_a,
            team_b_code=self.team_b,
            venue_name=self.venue_name,
            innings=self.innings,
            batting_team_code=self.batting_team,
            runs=self.runs,
            wickets=self.wickets,
            balls_bowled=self.balls_bowled,
            target=self.target,
            max_overs=self.max_overs,
        )


def _build_lineup(team_code: str) -> tuple[List[str], List[str]]:
    roster = get_players_by_team(team_code)
    bat_order = [p.name for p in roster if p.role in ("Batter", "Wicketkeeper")]
    all_rounders = [p.name for p in roster if p.role == "All-Rounder"]
    bowlers = [p.name for p in roster if p.role == "Bowler"]
    lineup = bat_order + all_rounders + bowlers
    # Pad up to 11 with realistic squad slots if needed
    while len(lineup) < 11:
        lineup.append(f"{team_code} Batter #{len(lineup) + 1}")
    bowling_pool = bowlers + all_rounders
    if not bowling_pool:
        bowling_pool = lineup[-4:]
    return lineup[:11], bowling_pool


def _init_innings(state: MatchState, batting_team: str, bowling_team: str, innings: int) -> None:
    state.innings = innings
    state.batting_team = batting_team
    state.bowling_team = bowling_team
    state.runs = 0
    state.wickets = 0
    state.balls_bowled = 0
    state.partnership_runs = 0
    state.partnership_balls = 0
    state.last_6_balls = []
    state.extras_runs = 0
    state.wides = 0
    state.no_balls = 0
    state.fall_of_wickets = []
    state._current_over_runs = 0
    state._current_over_wickets = 0

    lineup, bowl_pool = _build_lineup(batting_team)
    _, opp_bowl_pool = _build_lineup(bowling_team)
    state._lineup = lineup
    state._bowling_pool = opp_bowl_pool
    state.batters = {lineup[0]: BatterLine(lineup[0]), lineup[1]: BatterLine(lineup[1])}
    state.bowlers = {b: BowlerLine(b) for b in opp_bowl_pool}
    state.striker = lineup[0]
    state.non_striker = lineup[1]
    state.current_bowler = opp_bowl_pool[0]
    state._next_batter_idx = 2


def create_match(
    match_id: str,
    team_a: str,
    team_b: str,
    venue_name: str,
    bat_first: Optional[str] = None,
    seed: int = 42,
) -> MatchState:
    """Initialize a fresh T20 match ready for simulation."""
    bat_first = bat_first or team_a
    bowl_first = team_b if bat_first == team_a else team_a
    team_a_prof = get_team_profile(team_a)
    team_b_prof = get_team_profile(team_b)
    league = "IPL" if (team_a_prof.league == "IPL" or team_b_prof.league == "IPL") else "INTL"
    state = MatchState(
        match_id=match_id,
        title=f"{team_a_prof.name} vs {team_b_prof.name}",
        team_a=team_a,
        team_b=team_b,
        venue_name=venue_name,
        innings=1,
        batting_team=bat_first,
        bowling_team=bowl_first,
        league=league,
        _rng_seed=seed,
    )
    _init_innings(state, bat_first, bowl_first, innings=1)
    return state


def _player_lookup(name: str) -> Optional[PlayerProfile]:
    for p in PLAYERS:
        if p.name == name:
            return p
    return None


def step_ball(state: MatchState) -> MatchState:
    """Simulate a single delivery and update score, stats, commentary, and win probability."""
    if state.status == "COMPLETED":
        return state

    rng = random.Random(state._rng_seed + state.innings * 1000 + state.balls_bowled)
    venue = get_venue_profile(state.venue_name)
    bat_team = get_team_profile(state.batting_team)
    bowl_team = get_team_profile(state.bowling_team)

    over_idx = state.balls_bowled // 6  # 0..19
    ball_in_over = (state.balls_bowled % 6) + 1
    over_ball_label = f"{over_idx}.{ball_in_over}"

    # Determine phase aggression & wicket probability
    if over_idx < 6:
        phase = "powerplay"
        base_rr = bat_team.powerplay_rr
        phase_wkt_prob = 0.042
    elif over_idx < 15:
        phase = "middle"
        base_rr = bat_team.middle_rr
        phase_wkt_prob = 0.046
    else:
        phase = "death"
        base_rr = bat_team.death_rr
        phase_wkt_prob = 0.078

    # Chase urgency adjustment in 2nd innings
    if state.innings == 2 and state.target is not None:
        balls_rem = max(1, 120 - state.balls_bowled)
        req_rr = (state.target - state.runs) / (balls_rem / 6.0)
        if req_rr > base_rr + 2.0:
            base_rr += min(2.4, (req_rr - base_rr) * 0.35)
            phase_wkt_prob += 0.018

    # Adjust by venue par & batter/bowler skill
    batter_prof = _player_lookup(state.striker)
    bowler_prof = _player_lookup(state.current_bowler)
    batter_sr_boost = ((batter_prof.strike_rate - 135.0) / 140.0) if batter_prof else 0.0
    bowler_econ_mod = ((bowler_prof.bowl_econ - 7.6) / 15.0) if bowler_prof else 0.0
    venue_mod = (venue.par_score - 175) / 110.0

    scoring_factor = max(0.7, 1.0 + batter_sr_boost * 0.35 + bowler_econ_mod * 0.3 + venue_mod)
    wkt_prob = max(0.02, min(0.14, phase_wkt_prob - batter_sr_boost * 0.01 + (1.0 - scoring_factor) * 0.015))

    # Outcome probabilities: W, 0, 1, 2, 4, 6
    roll = rng.random()
    batter_line = state.batters[state.striker]
    bowler_line = state.bowlers[state.current_bowler]

    is_wicket = False
    is_four = False
    is_six = False
    is_extra = False
    runs_scored = 0

    if roll < wkt_prob:
        is_wicket = True
        dismissal_types = [
            f"c sub b {state.current_bowler}",
            f"b {state.current_bowler}",
            f"lbw b {state.current_bowler}",
            f"c behind b {state.current_bowler}",
        ]
        batter_line.out = True
        batter_line.dismissal = rng.choice(dismissal_types)
        batter_line.balls += 1
        bowler_line.balls += 1
        bowler_line.wickets += 1
        state.wickets += 1
        state._current_over_wickets += 1
        state.fall_of_wickets.append(f"{state.runs}/{state.wickets} ({over_ball_label}, {state.striker})")
        token = "W"
        commentary = f"WICKET! {state.current_bowler} strikes — {state.striker} ({batter_line.runs} off {batter_line.balls}) departs ({batter_line.dismissal})!"
    elif roll < wkt_prob + 0.03:
        is_extra = True
        is_nb = rng.random() < 0.35
        runs_scored = 2 if is_nb else 1
        state.extras_runs += runs_scored
        if is_nb:
            state.no_balls += 1
            batter_line.runs += 1
            token = "1nb"
            commentary = f"NO BALL + 1! {state.current_bowler} oversteps — extra run awarded to {state.batting_team}."
        else:
            state.wides += 1
            token = "1wd"
            commentary = f"WIDE! {state.current_bowler} drifts down leg — 1 extra added."
        batter_line.balls += 1
        bowler_line.balls += 1
        bowler_line.runs += runs_scored
        state.runs += runs_scored
        state._current_over_runs += runs_scored
        state.partnership_runs += runs_scored
    else:
        # Run distribution scaled by scoring_factor and phase
        r_roll = rng.random()
        p_six = min(0.14, (0.045 if phase != "death" else 0.085) * scoring_factor)
        p_four = min(0.20, (0.11 if phase != "middle" else 0.085) * scoring_factor)
        p_two = 0.08
        p_one = 0.40

        if r_roll < p_six:
            runs_scored = 6
            is_six = True
            batter_line.sixes += 1
            token = "6"
            commentary = f"SIX! {state.striker} launches {state.current_bowler} cleanly over the ropes!"
        elif r_roll < p_six + p_four:
            runs_scored = 4
            is_four = True
            batter_line.fours += 1
            token = "4"
            commentary = f"FOUR! Crisp boundary by {state.striker} off {state.current_bowler}."
        elif r_roll < p_six + p_four + p_two:
            runs_scored = 2
            token = "2"
            commentary = f"Two runs pushed into the gap by {state.striker}."
        elif r_roll < p_six + p_four + p_two + p_one:
            runs_scored = 1
            token = "1"
            commentary = f"Single rotated to keep the scoreboard moving."
        else:
            runs_scored = 0
            token = "•"
            commentary = f"Dot ball — disciplined length from {state.current_bowler}."

        batter_line.runs += runs_scored
        batter_line.balls += 1
        bowler_line.balls += 1
        bowler_line.runs += runs_scored
        state.runs += runs_scored
        state._current_over_runs += runs_scored
        state.partnership_runs += runs_scored

    state.balls_bowled += 1
    state.partnership_balls += 1
    state.last_6_balls = (state.last_6_balls + [token])[-6:]

    # Handle wicket replacement
    if is_wicket:
        state.partnership_runs = 0
        state.partnership_balls = 0
        if state.wickets < 10 and state._next_batter_idx < len(state._lineup):
            new_batter = state._lineup[state._next_batter_idx]
            state._next_batter_idx += 1
            state.batters[new_batter] = BatterLine(new_batter)
            state.striker = new_batter

    # Rotate strike on odd runs
    if not is_wicket and runs_scored % 2 == 1:
        state.striker, state.non_striker = state.non_striker, state.striker

    # Compute live win prob after ball
    wp = state.latest_win_prob()

    state.ball_log.insert(
        0,
        BallEvent(
            innings=state.innings,
            over_ball=over_ball_label,
            batting_team=state.batting_team,
            batter=batter_line.name,
            bowler=state.current_bowler,
            runs=runs_scored,
            is_wicket=is_wicket,
            is_four=is_four,
            is_six=is_six,
            commentary=commentary,
            win_prob_a=wp.prob_team_a,
            win_prob_b=wp.prob_team_b,
            is_extra=is_extra,
        ),
    )
    state.ball_log = state.ball_log[:60]

    # End of over snapshot & bowler rotation
    over_ended = state.balls_bowled % 6 == 0
    innings_ended = (
        state.balls_bowled >= 120
        or state.wickets >= 10
        or (state.innings == 2 and state.target is not None and state.runs >= state.target)
    )

    if over_ended or innings_ended:
        completed_over_num = (state.balls_bowled + 5) // 6
        rr = round(state.runs / (state.balls_bowled / 6.0), 2) if state.balls_bowled > 0 else 0.0
        state.over_history.append(
            OverSnapshot(
                innings=state.innings,
                over=completed_over_num,
                batting_team=state.batting_team,
                runs_in_over=state._current_over_runs,
                wickets_in_over=state._current_over_wickets,
                cumulative_runs=state.runs,
                cumulative_wickets=state.wickets,
                run_rate=rr,
                win_prob_a=wp.prob_team_a,
                win_prob_b=wp.prob_team_b,
            )
        )
        state._current_over_runs = 0
        state._current_over_wickets = 0

        if over_ended and not innings_ended:
            state.striker, state.non_striker = state.non_striker, state.striker
            next_bowl_idx = (state.balls_bowled // 6) % len(state._bowling_pool)
            state.current_bowler = state._bowling_pool[next_bowl_idx]

    # Innings / Match transitions
    if innings_ended:
        if state.innings == 1:
            state.first_innings_score = state.runs
            state.first_innings_wickets = state.wickets
            state.first_innings_overs = state.overs_str
            state.first_innings_team = state.batting_team
            state.target = state.runs + 1
            _init_innings(state, state.bowling_team, state.batting_team, innings=2)
        else:
            state.status = "COMPLETED"
            if state.target is not None and state.runs >= state.target:
                wkts_left = 10 - state.wickets
                state.result_text = f"{get_team_profile(state.batting_team).name} won by {wkts_left} wickets ({120 - state.balls_bowled} balls left)"
            elif state.target is not None and state.runs == state.target - 1:
                state.result_text = "Match Tied!"
            else:
                margin = (state.first_innings_score or 0) - state.runs
                state.result_text = f"{get_team_profile(state.bowling_team).name} won by {margin} runs"

    return state


def advance_overs(state: MatchState, overs: int = 1) -> MatchState:
    """Advance simulation by `overs` overs (or until innings/match ends)."""
    target_balls = overs * 6
    for _ in range(target_balls):
        if state.status == "COMPLETED":
            break
        prev_innings = state.innings
        step_ball(state)
        if state.innings != prev_innings:
            # Pause nicely at innings break / start of chase
            break
    return state


def create_default_live_matches() -> Dict[str, MatchState]:
    """Create three active live fixtures at exciting live moments."""
    # Match 1: IND vs AUS (2nd innings chase at Wankhede, over 13.4)
    m1 = create_match("ind_aus_wankhede", "IND", "AUS", "Wankhede Stadium, Mumbai", bat_first="AUS", seed=101)
    for _ in range(120):
        if m1.innings == 2:
            break
        step_ball(m1)
    for _ in range(82):  # 13.4 overs into chase
        if m1.status == "COMPLETED":
            break
        step_ball(m1)

    # Match 2: ENG vs PAK (1st innings, over 11.2 at Lord's)
    m2 = create_match("eng_pak_lords", "ENG", "PAK", "Lord's, London", bat_first="ENG", seed=205)
    for _ in range(68):
        step_ball(m2)

    # Match 3: SA vs NZ (2nd innings chase at Newlands, over 16.0)
    m3 = create_match("sa_nz_newlands", "SA", "NZ", "Newlands, Cape Town", bat_first="NZ", seed=309)
    for _ in range(120):
        if m3.innings == 2:
            break
        step_ball(m3)
    for _ in range(96):
        if m3.status == "COMPLETED":
            break
        step_ball(m3)

    # Match 4 (IPL): CSK vs MI (2nd innings chase at Chepauk, over 15.2)
    m4 = create_match("csk_mi_chepauk", "CSK", "MI", "MA Chidambaram, Chennai", bat_first="MI", seed=411)
    for _ in range(120):
        if m4.innings == 2:
            break
        step_ball(m4)
    for _ in range(92):
        if m4.status == "COMPLETED":
            break
        step_ball(m4)

    # Match 5 (IPL): RCB vs KKR (1st innings, over 12.4 at Chinnaswamy)
    m5 = create_match("rcb_kkr_chinnaswamy", "RCB", "KKR", "M. Chinnaswamy Stadium, Bengaluru", bat_first="RCB", seed=512)
    for _ in range(76):
        step_ball(m5)

    # Match 6 (World Cup Qualifier Play-off): Canada vs Uganda (2nd innings chase at Mulpani)
    m_wc = create_match("wc_playoff_can_uga", "CAN", "UGA", "Mulpani Cricket Ground, Kathmandu", bat_first="UGA", seed=728)
    m_wc.title = "Canada vs Uganda — World Cup Qualifier Play-off"
    for _ in range(120):
        if m_wc.innings == 2:
            break
        step_ball(m_wc)
    for _ in range(74):
        if m_wc.status == "COMPLETED":
            break
        step_ball(m_wc)

    return {
        m_wc.match_id: m_wc,
        m1.match_id: m1,
        m2.match_id: m2,
        m3.match_id: m3,
        m4.match_id: m4,
        m5.match_id: m5,
    }


def create_upcoming_matches() -> Dict[str, MatchState]:
    """Create upcoming International, World Cup, and IPL fixtures."""
    specs = [
        ("upcoming_srh_rr", "SRH", "RR", "Rajiv Gandhi Intl Stadium, Hyderabad", "IPL", "T20", "Tomorrow • 19:30 IST"),
        ("upcoming_gt_dc", "GT", "DC", "Narendra Modi Stadium, Ahmedabad", "IPL", "T20", "23 Dec • 19:30 IST"),
        ("upcoming_ind_eng", "IND", "ENG", "Wankhede Stadium, Mumbai", "INTL", "ODI", "26 Dec • 14:00 IST"),
        ("upcoming_aus_sa_wc", "AUS", "SA", "Newlands, Cape Town", "INTL", "ODI", "29 Dec • 13:30 IST"),
    ]
    upcoming: Dict[str, MatchState] = {}
    for mid, ta, tb, venue, league, fmt, sched in specs:
        m = create_match(mid, ta, tb, venue, bat_first=ta, seed=901)
        m.status = "UPCOMING"
        m.league = league
        m.match_format = fmt
        m.api_status_note = f"Scheduled: {sched}"
        upcoming[mid] = m
    return upcoming


def create_completed_matches() -> Dict[str, MatchState]:
    """Create completed (old) IPL & International matches with full scorecards."""
    specs = [
        ("old_ind_pak_mcg", "IND", "PAK", "MCG, Melbourne", "PAK", 601),
        ("old_csk_gt_final", "CSK", "GT", "Narendra Modi Stadium, Ahmedabad", "GT", 602),
        ("old_mi_rcb_wankhede", "MI", "RCB", "Wankhede Stadium, Mumbai", "RCB", 603),
    ]
    completed: Dict[str, MatchState] = {}
    for mid, ta, tb, venue, bat_first, seed in specs:
        m = create_match(mid, ta, tb, venue, bat_first=bat_first, seed=seed)
        for _ in range(250):
            if m.status == "COMPLETED":
                break
            step_ball(m)
        completed[mid] = m
    return completed
