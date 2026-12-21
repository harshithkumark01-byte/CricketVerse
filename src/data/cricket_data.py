"""Structured T20 cricket teams, players, venues, head-to-head stats, and feed items."""

from dataclasses import dataclass, field
from typing import Dict, List


@dataclass(frozen=True)
class TeamProfile:
    code: str
    name: str
    primary_color: str
    secondary_color: str
    icc_rank: int
    win_pct_last_12m: float
    avg_first_innings: float
    powerplay_rr: float
    middle_rr: float
    death_rr: float
    powerplay_econ: float
    middle_econ: float
    death_econ: float
    vs_pace_sr: float
    vs_spin_sr: float
    chase_win_pct: float
    recent_form: List[str]
    league: str = "INTL"
    home_city: str = ""


@dataclass(frozen=True)
class PlayerProfile:
    player_id: str
    name: str
    team: str
    role: str  # Batter, All-Rounder, Bowler, Wicketkeeper
    batting_style: str
    bowling_style: str
    matches: int
    bat_avg: float
    strike_rate: float
    boundary_pct: float
    vs_pace_sr: float
    vs_spin_sr: float
    bowl_econ: float
    wickets_per_match: float
    recent_runs: List[int]
    recent_wickets: List[int]


@dataclass(frozen=True)
class VenueProfile:
    name: str
    city: str
    country: str
    par_score: int
    pitch_type: str  # Batting Paradise, Balanced, Spin Friendly, Pace & Seam
    pace_assist: float  # 0..1
    spin_assist: float  # 0..1
    chase_win_pct: float


@dataclass
class FeedItem:
    item_id: str
    title: str
    category: str  # Tactical Breakdown, Live Alert, Player Form, ML Insight, Match Preview
    teams: List[str]
    players: List[str]
    tags: List[str]
    summary: str
    published_mins_ago: int
    read_minutes: int
    base_popularity: float


TEAMS: Dict[str, TeamProfile] = {
    "IND": TeamProfile(
        code="IND",
        name="India",
        primary_color="#0078FF",
        secondary_color="#FF9933",
        icc_rank=1,
        win_pct_last_12m=76.5,
        avg_first_innings=184.2,
        powerplay_rr=9.15,
        middle_rr=8.45,
        death_rr=11.40,
        powerplay_econ=7.45,
        middle_econ=7.30,
        death_econ=9.35,
        vs_pace_sr=144.8,
        vs_spin_sr=149.2,
        chase_win_pct=72.0,
        recent_form=["W", "W", "W", "L", "W"],
    ),
    "AUS": TeamProfile(
        code="AUS",
        name="Australia",
        primary_color="#FFD100",
        secondary_color="#00843D",
        icc_rank=2,
        win_pct_last_12m=70.0,
        avg_first_innings=181.6,
        powerplay_rr=9.40,
        middle_rr=8.25,
        death_rr=11.15,
        powerplay_econ=7.80,
        middle_econ=7.75,
        death_econ=9.60,
        vs_pace_sr=149.5,
        vs_spin_sr=138.4,
        chase_win_pct=68.5,
        recent_form=["W", "L", "W", "W", "W"],
    ),
    "ENG": TeamProfile(
        code="ENG",
        name="England",
        primary_color="#CF142B",
        secondary_color="#00247D",
        icc_rank=3,
        win_pct_last_12m=64.0,
        avg_first_innings=179.4,
        powerplay_rr=9.55,
        middle_rr=8.10,
        death_rr=10.95,
        powerplay_econ=8.15,
        middle_econ=7.90,
        death_econ=10.05,
        vs_pace_sr=148.2,
        vs_spin_sr=135.8,
        chase_win_pct=63.0,
        recent_form=["L", "W", "W", "L", "W"],
    ),
    "SA": TeamProfile(
        code="SA",
        name="South Africa",
        primary_color="#007A4D",
        secondary_color="#FFB81C",
        icc_rank=4,
        win_pct_last_12m=62.5,
        avg_first_innings=176.8,
        powerplay_rr=8.70,
        middle_rr=8.15,
        death_rr=11.05,
        powerplay_econ=7.95,
        middle_econ=7.65,
        death_econ=9.80,
        vs_pace_sr=143.6,
        vs_spin_sr=139.0,
        chase_win_pct=58.0,
        recent_form=["W", "W", "L", "W", "L"],
    ),
    "NZ": TeamProfile(
        code="NZ",
        name="New Zealand",
        primary_color="#E5E7EB",
        secondary_color="#111827",
        icc_rank=5,
        win_pct_last_12m=60.0,
        avg_first_innings=173.5,
        powerplay_rr=8.50,
        middle_rr=7.95,
        death_rr=10.65,
        powerplay_econ=7.55,
        middle_econ=7.50,
        death_econ=9.50,
        vs_pace_sr=140.2,
        vs_spin_sr=137.5,
        chase_win_pct=61.0,
        recent_form=["L", "W", "L", "W", "W"],
    ),
    "PAK": TeamProfile(
        code="PAK",
        name="Pakistan",
        primary_color="#01411C",
        secondary_color="#22C55E",
        icc_rank=6,
        win_pct_last_12m=56.0,
        avg_first_innings=171.2,
        powerplay_rr=8.25,
        middle_rr=7.70,
        death_rr=10.50,
        powerplay_econ=7.40,
        middle_econ=7.85,
        death_econ=9.90,
        vs_pace_sr=138.8,
        vs_spin_sr=141.6,
        chase_win_pct=55.5,
        recent_form=["W", "L", "L", "W", "L"],
    ),
    "CAN": TeamProfile(
        code="CAN",
        name="Canada",
        primary_color="#D80621",
        secondary_color="#FFFFFF",
        icc_rank=16,
        win_pct_last_12m=54.0,
        avg_first_innings=162.5,
        powerplay_rr=7.65,
        middle_rr=7.10,
        death_rr=9.55,
        powerplay_econ=7.55,
        middle_econ=7.40,
        death_econ=9.30,
        vs_pace_sr=128.4,
        vs_spin_sr=131.0,
        chase_win_pct=53.0,
        recent_form=["W", "W", "L", "W", "L"],
    ),
    "UGA": TeamProfile(
        code="UGA",
        name="Uganda",
        primary_color="#D97706",
        secondary_color="#111827",
        icc_rank=18,
        win_pct_last_12m=51.0,
        avg_first_innings=156.0,
        powerplay_rr=7.30,
        middle_rr=6.95,
        death_rr=9.20,
        powerplay_econ=7.40,
        middle_econ=7.25,
        death_econ=9.15,
        vs_pace_sr=124.5,
        vs_spin_sr=127.8,
        chase_win_pct=50.5,
        recent_form=["L", "W", "W", "L", "W"],
    ),
    # IPL Franchises
    "CSK": TeamProfile(
        code="CSK",
        name="Chennai Super Kings",
        primary_color="#F9CD05",
        secondary_color="#1C3C8C",
        icc_rank=1,
        win_pct_last_12m=61.5,
        avg_first_innings=185.4,
        powerplay_rr=8.95,
        middle_rr=8.35,
        death_rr=11.45,
        powerplay_econ=7.90,
        middle_econ=7.55,
        death_econ=9.40,
        vs_pace_sr=145.2,
        vs_spin_sr=150.8,
        chase_win_pct=65.0,
        recent_form=["W", "W", "L", "W", "W"],
        league="IPL",
        home_city="Chennai",
    ),
    "MI": TeamProfile(
        code="MI",
        name="Mumbai Indians",
        primary_color="#004BA0",
        secondary_color="#D1AB3E",
        icc_rank=2,
        win_pct_last_12m=59.0,
        avg_first_innings=189.2,
        powerplay_rr=9.35,
        middle_rr=8.55,
        death_rr=11.80,
        powerplay_econ=8.10,
        middle_econ=7.85,
        death_econ=9.15,
        vs_pace_sr=149.4,
        vs_spin_sr=144.6,
        chase_win_pct=64.0,
        recent_form=["W", "L", "W", "W", "W"],
        league="IPL",
        home_city="Mumbai",
    ),
    "RCB": TeamProfile(
        code="RCB",
        name="Royal Challengers Bengaluru",
        primary_color="#EC1C24",
        secondary_color="#2B2A29",
        icc_rank=3,
        win_pct_last_12m=60.5,
        avg_first_innings=191.8,
        powerplay_rr=9.60,
        middle_rr=8.70,
        death_rr=11.55,
        powerplay_econ=8.45,
        middle_econ=8.30,
        death_econ=10.10,
        vs_pace_sr=151.2,
        vs_spin_sr=143.0,
        chase_win_pct=61.0,
        recent_form=["W", "W", "W", "L", "W"],
        league="IPL",
        home_city="Bengaluru",
    ),
    "KKR": TeamProfile(
        code="KKR",
        name="Kolkata Knight Riders",
        primary_color="#6D28D9",
        secondary_color="#F59E0B",
        icc_rank=4,
        win_pct_last_12m=66.0,
        avg_first_innings=193.0,
        powerplay_rr=10.05,
        middle_rr=8.85,
        death_rr=11.65,
        powerplay_econ=8.05,
        middle_econ=7.50,
        death_econ=9.55,
        vs_pace_sr=150.5,
        vs_spin_sr=148.2,
        chase_win_pct=66.5,
        recent_form=["W", "W", "L", "W", "W"],
        league="IPL",
        home_city="Kolkata",
    ),
    "SRH": TeamProfile(
        code="SRH",
        name="Sunrisers Hyderabad",
        primary_color="#F26522",
        secondary_color="#1F2937",
        icc_rank=5,
        win_pct_last_12m=62.0,
        avg_first_innings=198.4,
        powerplay_rr=10.65,
        middle_rr=8.95,
        death_rr=11.90,
        powerplay_econ=8.55,
        middle_econ=8.25,
        death_econ=10.05,
        vs_pace_sr=156.0,
        vs_spin_sr=147.4,
        chase_win_pct=58.5,
        recent_form=["W", "L", "W", "W", "L"],
        league="IPL",
        home_city="Hyderabad",
    ),
    "RR": TeamProfile(
        code="RR",
        name="Rajasthan Royals",
        primary_color="#EA1A85",
        secondary_color="#254AA5",
        icc_rank=6,
        win_pct_last_12m=57.0,
        avg_first_innings=186.5,
        powerplay_rr=9.10,
        middle_rr=8.40,
        death_rr=11.10,
        powerplay_econ=8.00,
        middle_econ=7.90,
        death_econ=9.70,
        vs_pace_sr=146.0,
        vs_spin_sr=145.5,
        chase_win_pct=60.0,
        recent_form=["L", "W", "W", "L", "W"],
        league="IPL",
        home_city="Jaipur",
    ),
    "DC": TeamProfile(
        code="DC",
        name="Delhi Capitals",
        primary_color="#0070F3",
        secondary_color="#EF1B23",
        icc_rank=7,
        win_pct_last_12m=55.5,
        avg_first_innings=184.0,
        powerplay_rr=9.25,
        middle_rr=8.20,
        death_rr=11.00,
        powerplay_econ=8.20,
        middle_econ=7.80,
        death_econ=9.85,
        vs_pace_sr=144.8,
        vs_spin_sr=141.9,
        chase_win_pct=57.5,
        recent_form=["W", "L", "W", "L", "W"],
        league="IPL",
        home_city="Delhi",
    ),
    "PBKS": TeamProfile(
        code="PBKS",
        name="Punjab Kings",
        primary_color="#ED1B24",
        secondary_color="#CBD5E1",
        icc_rank=8,
        win_pct_last_12m=54.0,
        avg_first_innings=188.0,
        powerplay_rr=9.45,
        middle_rr=8.35,
        death_rr=11.25,
        powerplay_econ=8.50,
        middle_econ=8.15,
        death_econ=10.15,
        vs_pace_sr=147.2,
        vs_spin_sr=140.5,
        chase_win_pct=56.0,
        recent_form=["L", "W", "L", "W", "W"],
        league="IPL",
        home_city="Mohali",
    ),
    "GT": TeamProfile(
        code="GT",
        name="Gujarat Titans",
        primary_color="#38BDF8",
        secondary_color="#B8860B",
        icc_rank=9,
        win_pct_last_12m=60.0,
        avg_first_innings=185.0,
        powerplay_rr=8.85,
        middle_rr=8.45,
        death_rr=11.30,
        powerplay_econ=7.95,
        middle_econ=7.65,
        death_econ=9.50,
        vs_pace_sr=143.5,
        vs_spin_sr=146.0,
        chase_win_pct=67.0,
        recent_form=["W", "W", "L", "W", "L"],
        league="IPL",
        home_city="Ahmedabad",
    ),
    "LSG": TeamProfile(
        code="LSG",
        name="Lucknow Super Giants",
        primary_color="#0057E7",
        secondary_color="#F97316",
        icc_rank=10,
        win_pct_last_12m=53.5,
        avg_first_innings=183.5,
        powerplay_rr=8.75,
        middle_rr=8.30,
        death_rr=11.20,
        powerplay_econ=8.15,
        middle_econ=7.95,
        death_econ=9.90,
        vs_pace_sr=143.0,
        vs_spin_sr=144.2,
        chase_win_pct=55.0,
        recent_form=["L", "W", "L", "L", "W"],
        league="IPL",
        home_city="Lucknow",
    ),
}


VENUES: Dict[str, VenueProfile] = {
    "Wankhede Stadium, Mumbai": VenueProfile(
        name="Wankhede Stadium, Mumbai",
        city="Mumbai",
        country="India",
        par_score=188,
        pitch_type="Batting Paradise",
        pace_assist=0.45,
        spin_assist=0.35,
        chase_win_pct=58.0,
    ),
    "MCG, Melbourne": VenueProfile(
        name="MCG, Melbourne",
        city="Melbourne",
        country="Australia",
        par_score=174,
        pitch_type="Pace & Seam",
        pace_assist=0.72,
        spin_assist=0.30,
        chase_win_pct=52.0,
    ),
    "Lord's, London": VenueProfile(
        name="Lord's, London",
        city="London",
        country="England",
        par_score=170,
        pitch_type="Balanced",
        pace_assist=0.62,
        spin_assist=0.42,
        chase_win_pct=49.0,
    ),
    "Eden Gardens, Kolkata": VenueProfile(
        name="Eden Gardens, Kolkata",
        city="Kolkata",
        country="India",
        par_score=184,
        pitch_type="Batting Paradise",
        pace_assist=0.48,
        spin_assist=0.52,
        chase_win_pct=57.0,
    ),
    "MA Chidambaram, Chennai": VenueProfile(
        name="MA Chidambaram, Chennai",
        city="Chennai",
        country="India",
        par_score=164,
        pitch_type="Spin Friendly",
        pace_assist=0.38,
        spin_assist=0.82,
        chase_win_pct=46.0,
    ),
    "Newlands, Cape Town": VenueProfile(
        name="Newlands, Cape Town",
        city="Cape Town",
        country="South Africa",
        par_score=172,
        pitch_type="Pace & Seam",
        pace_assist=0.76,
        spin_assist=0.32,
        chase_win_pct=51.0,
    ),
    "M. Chinnaswamy Stadium, Bengaluru": VenueProfile(
        name="M. Chinnaswamy Stadium, Bengaluru",
        city="Bengaluru",
        country="India",
        par_score=202,
        pitch_type="Batting Paradise",
        pace_assist=0.35,
        spin_assist=0.38,
        chase_win_pct=60.0,
    ),
    "Narendra Modi Stadium, Ahmedabad": VenueProfile(
        name="Narendra Modi Stadium, Ahmedabad",
        city="Ahmedabad",
        country="India",
        par_score=186,
        pitch_type="Balanced",
        pace_assist=0.58,
        spin_assist=0.45,
        chase_win_pct=55.0,
    ),
    "Rajiv Gandhi Intl Stadium, Hyderabad": VenueProfile(
        name="Rajiv Gandhi Intl Stadium, Hyderabad",
        city="Hyderabad",
        country="India",
        par_score=196,
        pitch_type="Batting Paradise",
        pace_assist=0.42,
        spin_assist=0.44,
        chase_win_pct=54.0,
    ),
    "Sawai Mansingh Stadium, Jaipur": VenueProfile(
        name="Sawai Mansingh Stadium, Jaipur",
        city="Jaipur",
        country="India",
        par_score=180,
        pitch_type="Balanced",
        pace_assist=0.52,
        spin_assist=0.50,
        chase_win_pct=58.0,
    ),
    "Arun Jaitley Stadium, Delhi": VenueProfile(
        name="Arun Jaitley Stadium, Delhi",
        city="Delhi",
        country="India",
        par_score=192,
        pitch_type="Batting Paradise",
        pace_assist=0.44,
        spin_assist=0.54,
        chase_win_pct=56.0,
    ),
    "Mulpani Cricket Ground, Kathmandu": VenueProfile(
        name="Mulpani Cricket Ground, Kathmandu",
        city="Kathmandu",
        country="Nepal",
        par_score=158,
        pitch_type="Balanced",
        pace_assist=0.55,
        spin_assist=0.52,
        chase_win_pct=54.0,
    ),
}


PLAYERS: List[PlayerProfile] = [
    # India
    PlayerProfile("ind_sky", "Suryakumar Yadav", "IND", "Batter", "Right-hand", "Right-arm offbreak", 78, 41.2, 168.4, 23.5, 165.0, 174.0, 0.0, 0.0, [54, 71, 22, 83, 41], [0, 0, 0, 0, 0]),
    PlayerProfile("ind_jaiswal", "Yashasvi Jaiswal", "IND", "Batter", "Left-hand", "Legbreak", 34, 37.8, 164.1, 22.8, 167.2, 158.9, 0.0, 0.0, [68, 19, 45, 74, 31], [0, 0, 0, 0, 0]),
    PlayerProfile("ind_gill", "Shubman Gill", "IND", "Batter", "Right-hand", "Right-arm offbreak", 42, 34.5, 142.8, 18.2, 146.5, 138.0, 0.0, 0.0, [39, 52, 14, 61, 44], [0, 0, 0, 0, 0]),
    PlayerProfile("ind_pant", "Rishabh Pant", "IND", "Wicketkeeper", "Left-hand", "None", 76, 26.8, 134.6, 17.5, 131.0, 141.5, 0.0, 0.0, [33, 47, 18, 29, 55], [0, 0, 0, 0, 0]),
    PlayerProfile("ind_pandya", "Hardik Pandya", "IND", "All-Rounder", "Right-hand", "Right-arm medium-fast", 109, 28.4, 147.6, 19.4, 144.0, 152.5, 8.22, 0.88, [27, 41, 15, 34, 48], [1, 2, 1, 0, 2]),
    PlayerProfile("ind_bumrah", "Jasprit Bumrah", "IND", "Bowler", "Right-hand", "Right-arm fast", 74, 8.5, 92.0, 8.0, 95.0, 88.0, 6.27, 1.38, [4, 2, 0, 7, 1], [2, 3, 2, 1, 3]),
    PlayerProfile("ind_kuldeep", "Kuldeep Yadav", "IND", "Bowler", "Left-hand", "Left-arm wrist-spin", 46, 9.2, 88.0, 6.5, 84.0, 92.0, 6.74, 1.52, [2, 6, 0, 1, 3], [2, 1, 3, 2, 2]),

    # Australia
    PlayerProfile("aus_head", "Travis Head", "AUS", "Batter", "Left-hand", "Right-arm offbreak", 44, 34.9, 162.5, 22.9, 168.4, 153.0, 8.4, 0.2, [76, 28, 62, 11, 58], [0, 0, 1, 0, 0]),
    PlayerProfile("aus_marsh", "Mitchell Marsh", "AUS", "All-Rounder", "Right-hand", "Right-arm medium", 68, 33.4, 140.8, 18.5, 145.0, 134.2, 8.15, 0.45, [44, 31, 67, 18, 29], [1, 0, 1, 0, 1]),
    PlayerProfile("aus_maxwell", "Glenn Maxwell", "AUS", "All-Rounder", "Right-hand", "Right-arm offbreak", 116, 30.2, 156.8, 21.4, 151.0, 164.0, 7.62, 0.52, [19, 64, 8, 51, 38], [1, 1, 0, 2, 1]),
    PlayerProfile("aus_inglis", "Josh Inglis", "AUS", "Wicketkeeper", "Right-hand", "None", 35, 31.6, 154.2, 20.1, 152.0, 157.8, 0.0, 0.0, [48, 22, 65, 19, 34], [0, 0, 0, 0, 0]),
    PlayerProfile("aus_cummins", "Pat Cummins", "AUS", "Bowler", "Right-hand", "Right-arm fast", 60, 13.8, 126.5, 13.0, 130.0, 120.0, 7.38, 1.18, [12, 18, 7, 14, 9], [2, 1, 2, 2, 1]),
    PlayerProfile("aus_zampa", "Adam Zampa", "AUS", "Bowler", "Right-hand", "Legbreak googly", 96, 7.2, 89.0, 5.0, 86.0, 92.0, 7.25, 1.29, [3, 0, 5, 2, 1], [2, 2, 1, 3, 2]),
    PlayerProfile("aus_starc", "Mitchell Starc", "AUS", "Bowler", "Left-hand", "Left-arm fast", 68, 10.4, 112.0, 11.5, 116.0, 105.0, 7.72, 1.24, [8, 14, 2, 9, 5], [1, 2, 3, 1, 2]),

    # England
    PlayerProfile("eng_salt", "Phil Salt", "ENG", "Wicketkeeper", "Right-hand", "None", 40, 35.8, 166.2, 23.1, 171.0, 159.0, 0.0, 0.0, [58, 82, 14, 43, 61], [0, 0, 0, 0, 0]),
    PlayerProfile("eng_buttler", "Jos Buttler", "ENG", "Batter", "Right-hand", "None", 128, 36.4, 147.8, 19.8, 151.4, 142.0, 0.0, 0.0, [45, 67, 29, 73, 18], [0, 0, 0, 0, 0]),
    PlayerProfile("eng_brook", "Harry Brook", "ENG", "Batter", "Right-hand", "Right-arm medium", 44, 31.2, 149.6, 19.1, 154.0, 143.5, 0.0, 0.0, [38, 54, 21, 46, 33], [0, 0, 0, 0, 0]),
    PlayerProfile("eng_livingstone", "Liam Livingstone", "ENG", "All-Rounder", "Right-hand", "Legbreak / Offbreak", 58, 26.9, 152.4, 20.4, 148.5, 158.0, 7.95, 0.65, [28, 49, 11, 37, 24], [1, 1, 2, 0, 1]),
    PlayerProfile("eng_archer", "Jofra Archer", "ENG", "Bowler", "Right-hand", "Right-arm fast", 32, 11.2, 118.0, 12.0, 122.0, 112.0, 7.64, 1.28, [6, 11, 4, 8, 2], [2, 2, 1, 3, 1]),
    PlayerProfile("eng_rashid", "Adil Rashid", "ENG", "Bowler", "Right-hand", "Legbreak", 120, 8.9, 96.0, 7.2, 92.0, 100.0, 7.36, 1.15, [4, 7, 1, 3, 5], [2, 1, 2, 2, 1]),

    # South Africa
    PlayerProfile("sa_qdk", "Quinton de Kock", "SA", "Wicketkeeper", "Left-hand", "None", 95, 32.1, 140.4, 18.8, 143.5, 136.0, 0.0, 0.0, [52, 18, 69, 24, 41], [0, 0, 0, 0, 0]),
    PlayerProfile("sa_klaasen", "Heinrich Klaasen", "SA", "Batter", "Right-hand", "None", 58, 28.5, 154.6, 20.6, 142.0, 173.5, 0.0, 0.0, [44, 61, 29, 75, 16], [0, 0, 0, 0, 0]),
    PlayerProfile("sa_stubbs", "Tristan Stubbs", "SA", "Batter", "Right-hand", "Right-arm offbreak", 36, 31.8, 146.2, 18.9, 144.0, 149.8, 0.0, 0.0, [34, 48, 27, 51, 22], [0, 0, 0, 0, 0]),
    PlayerProfile("sa_jansen", "Marco Jansen", "SA", "All-Rounder", "Right-hand", "Left-arm fast", 26, 18.4, 136.0, 16.5, 139.0, 131.0, 7.82, 1.12, [19, 28, 12, 24, 15], [2, 1, 2, 1, 2]),
    PlayerProfile("sa_rabada", "Kagiso Rabada", "SA", "Bowler", "Left-hand", "Right-arm fast", 68, 9.6, 102.0, 9.0, 105.0, 98.0, 8.10, 1.16, [5, 8, 2, 6, 4], [1, 2, 2, 1, 2]),

    # New Zealand
    PlayerProfile("nz_allen", "Finn Allen", "NZ", "Batter", "Right-hand", "None", 50, 25.8, 163.5, 22.4, 168.0, 156.0, 0.0, 0.0, [61, 12, 48, 74, 9], [0, 0, 0, 0, 0]),
    PlayerProfile("nz_conway", "Devon Conway", "NZ", "Wicketkeeper", "Left-hand", "None", 52, 38.4, 129.6, 15.2, 131.0, 127.5, 0.0, 0.0, [42, 56, 31, 48, 25], [0, 0, 0, 0, 0]),
    PlayerProfile("nz_mitchell", "Daryl Mitchell", "NZ", "All-Rounder", "Right-hand", "Right-arm medium", 72, 28.1, 139.5, 17.6, 137.0, 143.2, 8.40, 0.35, [37, 44, 19, 53, 28], [0, 1, 0, 1, 0]),
    PlayerProfile("nz_santner", "Mitchell Santner", "NZ", "All-Rounder", "Left-hand", "Slow left-arm orthodox", 110, 16.2, 122.4, 12.8, 120.0, 125.0, 7.04, 1.12, [14, 21, 9, 18, 11], [2, 1, 2, 1, 2]),
    PlayerProfile("nz_ferguson", "Lockie Ferguson", "NZ", "Bowler", "Right-hand", "Right-arm fast", 45, 7.1, 95.0, 6.0, 98.0, 90.0, 7.12, 1.38, [3, 5, 0, 4, 2], [2, 3, 1, 2, 2]),

    # Pakistan
    PlayerProfile("pak_babar", "Babar Azam", "PAK", "Batter", "Right-hand", "Right-arm offbreak", 128, 39.8, 129.4, 14.9, 132.0, 126.0, 0.0, 0.0, [51, 44, 68, 29, 37], [0, 0, 0, 0, 0]),
    PlayerProfile("pak_rizwan", "Mohammad Rizwan", "PAK", "Wicketkeeper", "Right-hand", "None", 104, 47.2, 126.8, 14.1, 128.5, 124.5, 0.0, 0.0, [58, 36, 49, 63, 21], [0, 0, 0, 0, 0]),
    PlayerProfile("pak_fakhar", "Fakhar Zaman", "PAK", "Batter", "Left-hand", "Slow left-arm orthodox", 92, 23.4, 134.8, 17.9, 136.0, 133.0, 0.0, 0.0, [29, 55, 14, 42, 18], [0, 0, 0, 0, 0]),
    PlayerProfile("pak_shaheen", "Shaheen Afridi", "PAK", "Bowler", "Left-hand", "Left-arm fast", 74, 11.4, 124.0, 13.5, 126.0, 121.0, 7.68, 1.34, [11, 16, 4, 9, 7], [2, 2, 3, 1, 2]),
    PlayerProfile("pak_shadab", "Shadab Khan", "PAK", "All-Rounder", "Right-hand", "Legbreak", 104, 18.6, 139.2, 17.2, 137.0, 142.0, 7.28, 1.08, [22, 15, 31, 19, 12], [1, 2, 1, 1, 2]),

    # IPL — Chennai Super Kings (CSK)
    PlayerProfile("ipl_ruturaj", "Ruturaj Gaikwad", "CSK", "Batter", "Right-hand", "Right-arm offbreak", 66, 41.7, 137.2, 18.0, 139.0, 135.0, 0.0, 0.0, [62, 41, 78, 19, 53], [0, 0, 0, 0, 0]),
    PlayerProfile("ipl_dube", "Shivam Dube", "CSK", "All-Rounder", "Left-hand", "Right-arm medium", 65, 30.8, 149.4, 21.5, 136.0, 168.0, 8.9, 0.25, [44, 66, 21, 39, 51], [0, 0, 1, 0, 0]),
    PlayerProfile("ipl_dhoni", "MS Dhoni", "CSK", "Wicketkeeper", "Right-hand", "Right-arm medium", 264, 39.1, 137.5, 18.8, 144.0, 129.0, 0.0, 0.0, [28, 37, 14, 42, 24], [0, 0, 0, 0, 0]),
    PlayerProfile("ipl_jadeja", "Ravindra Jadeja", "CSK", "All-Rounder", "Left-hand", "Slow left-arm orthodox", 240, 27.4, 129.8, 14.5, 131.0, 128.0, 7.62, 0.82, [24, 31, 18, 43, 19], [1, 2, 1, 0, 2]),
    PlayerProfile("ipl_pathirana", "Matheesha Pathirana", "CSK", "Bowler", "Right-hand", "Right-arm fast", 26, 4.0, 80.0, 4.0, 82.0, 76.0, 7.88, 1.54, [0, 2, 0, 1, 0], [3, 2, 2, 1, 3]),

    # IPL — Mumbai Indians (MI)
    PlayerProfile("ipl_rohit", "Rohit Sharma", "MI", "Batter", "Right-hand", "Right-arm offbreak", 257, 29.7, 131.6, 17.6, 135.0, 127.0, 0.0, 0.0, [49, 18, 68, 24, 55], [0, 0, 0, 0, 0]),
    PlayerProfile("ipl_tilak", "Tilak Varma", "MI", "Batter", "Left-hand", "Right-arm offbreak", 38, 39.8, 146.3, 19.2, 143.0, 151.0, 0.0, 0.0, [46, 63, 29, 51, 37], [0, 0, 0, 0, 0]),
    PlayerProfile("ipl_rickelton", "Ryan Rickelton", "MI", "Wicketkeeper", "Left-hand", "None", 22, 32.4, 148.5, 20.1, 151.0, 144.0, 0.0, 0.0, [52, 27, 61, 14, 39], [0, 0, 0, 0, 0]),
    PlayerProfile("ipl_boult", "Trent Boult", "MI", "Bowler", "Right-hand", "Left-arm fast-medium", 104, 8.2, 102.0, 8.5, 105.0, 96.0, 8.24, 1.21, [4, 7, 1, 3, 2], [2, 2, 1, 3, 1]),
    PlayerProfile("ipl_chahar", "Deepak Chahar", "MI", "Bowler", "Right-hand", "Right-arm medium", 81, 11.5, 118.0, 11.0, 120.0, 112.0, 7.98, 1.05, [9, 4, 12, 6, 3], [2, 1, 2, 1, 2]),

    # IPL — Royal Challengers Bengaluru (RCB)
    PlayerProfile("ipl_kohli", "Virat Kohli", "RCB", "Batter", "Right-hand", "Right-arm medium", 252, 38.7, 132.0, 16.4, 135.5, 127.8, 0.0, 0.0, [74, 42, 58, 83, 39], [0, 0, 0, 0, 0]),
    PlayerProfile("ipl_patidar", "Rajat Patidar", "RCB", "Batter", "Right-hand", "Right-arm offbreak", 29, 34.8, 158.9, 22.1, 148.0, 174.5, 0.0, 0.0, [52, 34, 67, 21, 49], [0, 0, 0, 0, 0]),
    PlayerProfile("ipl_jitesh", "Jitesh Sharma", "RCB", "Wicketkeeper", "Right-hand", "None", 40, 24.5, 151.6, 20.3, 154.0, 148.0, 0.0, 0.0, [31, 19, 44, 27, 15], [0, 0, 0, 0, 0]),
    PlayerProfile("ipl_hazlewood", "Josh Hazlewood", "RCB", "Bowler", "Left-hand", "Right-arm fast-medium", 30, 7.8, 88.0, 6.0, 91.0, 84.0, 7.92, 1.32, [2, 5, 0, 4, 1], [2, 2, 3, 1, 2]),
    PlayerProfile("ipl_bhuvi", "Bhuvneshwar Kumar", "RCB", "Bowler", "Right-hand", "Right-arm medium", 176, 8.9, 96.0, 7.5, 99.0, 92.0, 7.56, 1.08, [5, 8, 2, 6, 1], [1, 2, 2, 1, 2]),

    # IPL — Kolkata Knight Riders (KKR)
    PlayerProfile("ipl_narine", "Sunil Narine", "KKR", "All-Rounder", "Left-hand", "Right-arm offbreak", 177, 17.6, 165.8, 24.0, 169.0, 161.0, 6.73, 1.09, [48, 21, 85, 14, 39], [2, 1, 2, 2, 1]),
    PlayerProfile("ipl_russell", "Andre Russell", "KKR", "All-Rounder", "Right-hand", "Right-arm fast", 127, 29.2, 174.9, 25.4, 179.0, 168.0, 9.25, 0.94, [38, 61, 19, 47, 29], [1, 2, 1, 2, 1]),
    PlayerProfile("ipl_rinku", "Rinku Singh", "KKR", "Batter", "Left-hand", "Right-arm offbreak", 46, 31.4, 143.8, 18.6, 147.0, 139.0, 0.0, 0.0, [34, 48, 23, 55, 19], [0, 0, 0, 0, 0]),
    PlayerProfile("ipl_de_kock_kkr", "Rahmanullah Gurbaz", "KKR", "Wicketkeeper", "Right-hand", "None", 24, 26.2, 139.5, 18.4, 142.0, 136.0, 0.0, 0.0, [39, 14, 54, 22, 31], [0, 0, 0, 0, 0]),
    PlayerProfile("ipl_varun", "Varun Chakravarthy", "KKR", "Bowler", "Right-hand", "Legbreak googly", 71, 5.2, 78.0, 4.0, 75.0, 81.0, 7.56, 1.24, [1, 3, 0, 2, 0], [2, 3, 1, 2, 2]),

    # IPL — Sunrisers Hyderabad (SRH)
    PlayerProfile("ipl_abhishek", "Abhishek Sharma", "SRH", "All-Rounder", "Left-hand", "Slow left-arm orthodox", 63, 27.6, 158.4, 22.8, 161.0, 154.0, 8.6, 0.32, [66, 29, 75, 18, 52], [0, 1, 0, 0, 1]),
    PlayerProfile("ipl_ishan", "Ishan Kishan", "SRH", "Wicketkeeper", "Left-hand", "None", 105, 28.9, 137.8, 18.5, 141.0, 133.0, 0.0, 0.0, [44, 62, 19, 38, 29], [0, 0, 0, 0, 0]),
    PlayerProfile("ipl_nitish", "Nitish Kumar Reddy", "SRH", "All-Rounder", "Right-hand", "Right-arm medium", 18, 31.2, 144.6, 18.2, 142.0, 148.0, 8.8, 0.45, [37, 51, 24, 42, 18], [1, 0, 1, 1, 0]),
    PlayerProfile("ipl_shami", "Mohammed Shami", "SRH", "Bowler", "Right-hand", "Right-arm fast", 110, 6.8, 86.0, 7.0, 89.0, 82.0, 8.44, 1.18, [2, 4, 0, 3, 1], [2, 2, 1, 3, 1]),
    PlayerProfile("ipl_harshal", "Harshal Patel", "SRH", "Bowler", "Right-hand", "Right-arm medium", 106, 11.2, 124.0, 12.0, 126.0, 119.0, 8.74, 1.31, [7, 11, 3, 9, 4], [2, 3, 1, 2, 2]),

    # IPL — Rajasthan Royals (RR)
    PlayerProfile("ipl_samson", "Sanju Samson", "RR", "Wicketkeeper", "Right-hand", "None", 168, 30.7, 139.0, 18.7, 137.0, 142.0, 0.0, 0.0, [58, 32, 69, 21, 47], [0, 0, 0, 0, 0]),
    PlayerProfile("ipl_parag", "Riyan Parag", "RR", "All-Rounder", "Right-hand", "Legbreak", 70, 26.8, 138.4, 17.9, 136.0, 141.5, 8.45, 0.42, [49, 31, 64, 18, 41], [0, 1, 1, 0, 1]),
    PlayerProfile("ipl_hetmyer", "Shimron Hetmyer", "RR", "Batter", "Left-hand", "None", 72, 31.5, 153.2, 21.0, 157.0, 147.0, 0.0, 0.0, [36, 28, 45, 14, 33], [0, 0, 0, 0, 0]),
    PlayerProfile("ipl_sandeep", "Sandeep Sharma", "RR", "Bowler", "Right-hand", "Right-arm medium", 127, 6.4, 82.0, 5.0, 84.0, 79.0, 7.88, 1.11, [1, 3, 0, 2, 1], [2, 1, 2, 2, 1]),
    PlayerProfile("ipl_theekshana", "Maheesh Theekshana", "RR", "Bowler", "Right-hand", "Right-arm offbreak", 29, 7.0, 85.0, 5.5, 82.0, 88.0, 7.72, 1.04, [3, 1, 4, 2, 0], [1, 2, 1, 2, 1]),

    # IPL — Delhi Capitals (DC)
    PlayerProfile("ipl_kl_rahul", "KL Rahul", "DC", "Wicketkeeper", "Right-hand", "None", 132, 45.4, 134.6, 17.2, 137.0, 131.0, 0.0, 0.0, [61, 48, 72, 29, 54], [0, 0, 0, 0, 0]),
    PlayerProfile("ipl_axar", "Axar Patel", "DC", "All-Rounder", "Left-hand", "Slow left-arm orthodox", 150, 22.8, 131.4, 15.6, 128.0, 136.0, 7.28, 0.89, [29, 34, 18, 41, 22], [1, 2, 1, 1, 2]),
    PlayerProfile("ipl_faf", "Faf du Plessis", "DC", "Batter", "Right-hand", "Legbreak", 145, 35.9, 136.4, 18.1, 139.0, 132.0, 0.0, 0.0, [54, 23, 62, 18, 44], [0, 0, 0, 0, 0]),
    PlayerProfile("ipl_natarajan", "T Natarajan", "DC", "Bowler", "Left-hand", "Left-arm fast-medium", 61, 4.5, 76.0, 4.0, 78.0, 72.0, 8.84, 1.15, [0, 2, 1, 0, 1], [2, 2, 1, 2, 1]),
    PlayerProfile("ipl_mukesh", "Mukesh Kumar", "DC", "Bowler", "Right-hand", "Right-arm medium", 23, 6.2, 84.0, 5.0, 86.0, 80.0, 9.15, 1.09, [2, 1, 3, 0, 2], [1, 2, 2, 1, 1]),

    # IPL — Punjab Kings (PBKS)
    PlayerProfile("ipl_shreyas", "Shreyas Iyer", "PBKS", "Batter", "Right-hand", "Legbreak googly", 115, 32.3, 127.5, 15.8, 124.0, 134.0, 0.0, 0.0, [48, 39, 58, 22, 43], [0, 0, 0, 0, 0]),
    PlayerProfile("ipl_prabhsimran", "Prabhsimran Singh", "PBKS", "Wicketkeeper", "Right-hand", "None", 34, 24.8, 146.9, 20.4, 150.0, 142.0, 0.0, 0.0, [51, 16, 63, 12, 37], [0, 0, 0, 0, 0]),
    PlayerProfile("ipl_shashank", "Shashank Singh", "PBKS", "All-Rounder", "Right-hand", "Right-arm medium", 24, 38.4, 161.2, 22.0, 164.0, 156.0, 8.7, 0.36, [41, 55, 27, 46, 31], [0, 1, 0, 1, 0]),
    PlayerProfile("ipl_arshdeep", "Arshdeep Singh", "PBKS", "Bowler", "Left-hand", "Left-arm fast-medium", 65, 6.9, 90.0, 6.5, 93.0, 85.0, 8.95, 1.21, [3, 5, 1, 4, 2], [2, 2, 1, 3, 2]),
    PlayerProfile("ipl_chahal", "Yuzvendra Chahal", "PBKS", "Bowler", "Right-hand", "Legbreak googly", 160, 5.1, 74.0, 3.5, 72.0, 77.0, 7.84, 1.29, [1, 2, 0, 1, 0], [2, 3, 2, 1, 2]),

    # IPL — Gujarat Titans (GT)
    PlayerProfile("ipl_sai", "Sai Sudharsan", "GT", "Batter", "Left-hand", "Legbreak", 28, 47.0, 139.2, 17.5, 141.0, 137.0, 0.0, 0.0, [64, 49, 81, 38, 52], [0, 0, 0, 0, 0]),
    PlayerProfile("ipl_tewatia", "Rahul Tewatia", "GT", "All-Rounder", "Left-hand", "Legbreak", 93, 26.8, 134.9, 17.2, 137.0, 132.0, 8.10, 0.41, [29, 24, 36, 15, 28], [0, 1, 0, 1, 0]),
    PlayerProfile("ipl_sundar", "Washington Sundar", "GT", "All-Rounder", "Left-hand", "Right-arm offbreak", 62, 17.5, 118.4, 12.2, 116.0, 121.0, 7.54, 0.68, [22, 18, 29, 14, 19], [1, 1, 2, 0, 1]),
    PlayerProfile("ipl_rashid_gt", "Rashid Khan", "GT", "Bowler", "Right-hand", "Legbreak googly", 121, 14.8, 136.0, 16.0, 138.0, 133.0, 6.82, 1.26, [14, 21, 8, 18, 11], [2, 2, 3, 1, 2]),
    PlayerProfile("ipl_siraj", "Mohammed Siraj", "GT", "Bowler", "Right-hand", "Right-arm fast", 93, 6.5, 88.0, 6.0, 91.0, 83.0, 8.65, 1.04, [3, 1, 4, 2, 0], [2, 1, 2, 2, 1]),

    # IPL — Lucknow Super Giants (LSG)
    PlayerProfile("ipl_pooran", "Nicholas Pooran", "LSG", "Wicketkeeper", "Left-hand", "None", 76, 32.1, 162.3, 23.2, 158.0, 169.0, 0.0, 0.0, [59, 44, 71, 23, 48], [0, 0, 0, 0, 0]),
    PlayerProfile("ipl_markram", "Aiden Markram", "LSG", "Batter", "Right-hand", "Right-arm offbreak", 44, 29.8, 131.6, 15.9, 133.0, 130.0, 7.95, 0.35, [41, 29, 53, 17, 36], [0, 1, 0, 0, 0]),
    PlayerProfile("ipl_miller", "David Miller", "LSG", "Batter", "Left-hand", "None", 130, 36.2, 139.4, 18.0, 141.0, 137.0, 0.0, 0.0, [38, 46, 22, 51, 29], [0, 0, 0, 0, 0]),
    PlayerProfile("ipl_bishnoi", "Ravi Bishnoi", "LSG", "Bowler", "Right-hand", "Legbreak googly", 66, 6.1, 82.0, 4.5, 79.0, 85.0, 7.82, 1.02, [2, 4, 0, 3, 1], [1, 2, 2, 1, 2]),
    PlayerProfile("ipl_mayank", "Mayank Yadav", "LSG", "Bowler", "Right-hand", "Right-arm fast", 12, 4.0, 75.0, 3.0, 78.0, 70.0, 7.25, 1.45, [0, 1, 0, 2, 0], [3, 2, 1, 2, 2]),

    # Canada (World Cup Qualifier Play-off)
    PlayerProfile("can_dhaliwal", "Navneet Dhaliwal", "CAN", "Batter", "Right-hand", "Right-arm medium", 42, 34.2, 124.8, 15.2, 126.0, 122.0, 0.0, 0.0, [58, 34, 71, 22, 46], [0, 0, 0, 0, 0]),
    PlayerProfile("can_kirton", "Nicholas Kirton", "CAN", "Batter", "Left-hand", "Right-arm offbreak", 36, 31.6, 131.5, 16.8, 129.0, 135.0, 7.80, 0.30, [44, 61, 19, 52, 38], [0, 1, 0, 0, 0]),
    PlayerProfile("can_movva", "Shreyas Movva", "CAN", "Wicketkeeper", "Right-hand", "None", 28, 28.4, 119.6, 13.5, 121.0, 117.0, 0.0, 0.0, [31, 45, 18, 29, 37], [0, 0, 0, 0, 0]),
    PlayerProfile("can_saad", "Saad Bin Zafar", "CAN", "All-Rounder", "Left-hand", "Slow left-arm orthodox", 54, 19.5, 126.4, 13.8, 124.0, 129.0, 6.42, 1.24, [24, 18, 32, 11, 27], [2, 1, 2, 2, 1]),
    PlayerProfile("can_sana", "Kaleem Sana", "CAN", "Bowler", "Right-hand", "Left-arm medium-fast", 38, 8.4, 96.0, 7.5, 99.0, 91.0, 6.88, 1.48, [4, 7, 1, 6, 3], [2, 3, 2, 1, 2]),

    # Uganda (World Cup Qualifier Play-off)
    PlayerProfile("uga_sesazi", "Simon Ssesazi", "UGA", "Wicketkeeper", "Left-hand", "None", 62, 30.8, 121.4, 14.4, 123.0, 119.0, 0.0, 0.0, [49, 26, 63, 17, 42], [0, 0, 0, 0, 0]),
    PlayerProfile("uga_riazat", "Riazat Ali Shah", "UGA", "All-Rounder", "Right-hand", "Right-arm medium", 74, 33.1, 132.8, 16.5, 131.0, 135.0, 7.12, 0.96, [41, 55, 23, 48, 34], [1, 2, 1, 1, 2]),
    PlayerProfile("uga_ramjani", "Alpesh Ramjani", "UGA", "All-Rounder", "Left-hand", "Slow left-arm orthodox", 58, 22.7, 128.9, 15.1, 125.0, 133.0, 5.94, 1.56, [28, 19, 37, 14, 31], [2, 3, 2, 2, 3]),
    PlayerProfile("uga_masaba", "Brian Masaba", "UGA", "All-Rounder", "Right-hand", "Right-arm fast-medium", 66, 21.4, 118.2, 12.6, 120.0, 115.0, 6.75, 1.12, [19, 31, 12, 26, 22], [1, 2, 1, 2, 1]),
    PlayerProfile("uga_miyagi", "Juma Miyagi", "UGA", "Bowler", "Right-hand", "Right-arm medium-fast", 34, 9.2, 104.0, 8.2, 106.0, 99.0, 6.64, 1.42, [6, 9, 2, 8, 4], [2, 2, 3, 1, 2]),
]


# Head-to-head T20 wins: H2H[team_a][team_b] = (wins_a, wins_b)
HEAD_TO_HEAD: Dict[str, Dict[str, tuple]] = {
    "IND": {"AUS": (20, 11), "ENG": (14, 11), "SA": (17, 11), "NZ": (14, 10), "PAK": (10, 3)},
    "AUS": {"IND": (11, 20), "ENG": (12, 12), "SA": (17, 8), "NZ": (13, 6), "PAK": (14, 13)},
    "ENG": {"IND": (11, 14), "AUS": (12, 12), "SA": (12, 13), "NZ": (16, 10), "PAK": (21, 9)},
    "SA": {"IND": (11, 17), "AUS": (8, 17), "ENG": (13, 12), "NZ": (11, 4), "PAK": (12, 12)},
    "NZ": {"IND": (10, 14), "AUS": (6, 13), "ENG": (10, 16), "SA": (4, 11), "PAK": (20, 23)},
    "PAK": {"IND": (3, 10), "AUS": (13, 14), "ENG": (9, 21), "SA": (12, 12), "NZ": (23, 20)},
    # IPL Head-to-Head rivalries
    "CSK": {"MI": (17, 20), "RCB": (21, 11), "KKR": (19, 10), "SRH": (15, 6), "RR": (16, 13), "DC": (19, 11), "PBKS": (16, 14), "GT": (3, 4), "LSG": (1, 3)},
    "MI": {"CSK": (20, 17), "RCB": (19, 14), "KKR": (23, 11), "SRH": (13, 10), "RR": (15, 14), "DC": (19, 16), "PBKS": (17, 15), "GT": (2, 3), "LSG": (1, 5)},
    "RCB": {"CSK": (11, 21), "MI": (14, 19), "KKR": (14, 20), "SRH": (11, 13), "RR": (15, 14), "DC": (19, 11), "PBKS": (16, 17), "GT": (3, 2), "LSG": (3, 2)},
    "KKR": {"CSK": (10, 19), "MI": (11, 23), "RCB": (20, 14), "SRH": (18, 9), "RR": (14, 14), "DC": (18, 15), "PBKS": (21, 12), "GT": (2, 2), "LSG": (2, 3)},
    "SRH": {"CSK": (6, 15), "MI": (10, 13), "RCB": (13, 11), "KKR": (9, 18), "RR": (10, 9), "DC": (13, 11), "PBKS": (16, 7), "GT": (1, 3), "LSG": (1, 3)},
    "RR": {"CSK": (13, 16), "MI": (14, 15), "RCB": (14, 15), "KKR": (14, 14), "SRH": (9, 10), "DC": (15, 14), "PBKS": (16, 12), "GT": (1, 5), "LSG": (4, 1)},
    "DC": {"CSK": (11, 19), "MI": (16, 19), "RCB": (11, 19), "KKR": (15, 18), "SRH": (11, 13), "RR": (14, 15), "PBKS": (16, 17), "GT": (3, 2), "LSG": (2, 3)},
    "PBKS": {"CSK": (14, 16), "MI": (15, 17), "RCB": (17, 16), "KKR": (12, 21), "SRH": (7, 16), "RR": (12, 16), "DC": (17, 16), "GT": (2, 3), "LSG": (1, 3)},
    "GT": {"CSK": (4, 3), "MI": (3, 2), "RCB": (2, 3), "KKR": (2, 2), "SRH": (3, 1), "RR": (5, 1), "DC": (2, 3), "PBKS": (3, 2), "LSG": (4, 1)},
    "LSG": {"CSK": (3, 1), "MI": (5, 1), "RCB": (2, 3), "KKR": (3, 2), "SRH": (3, 1), "RR": (1, 4), "DC": (3, 2), "PBKS": (3, 1), "GT": (1, 4)},
}


FEED_ITEMS: List[FeedItem] = [
    FeedItem(
        item_id="feed_01",
        title="How Suryakumar Yadav Disrupts Death-Over Pace Blueprints",
        category="Tactical Breakdown",
        teams=["IND", "AUS"],
        players=["Suryakumar Yadav", "Pat Cummins", "Mitchell Starc"],
        tags=["death overs", "strike rate", "360 batting", "pace matchup", "tactics"],
        summary="Shot-zone tracking shows SKY scoring at 212 SR behind square in overs 16-20 against hard lengths.",
        published_mins_ago=14,
        read_minutes=4,
        base_popularity=0.92,
    ),
    FeedItem(
        item_id="feed_02",
        title="Win Probability Swings: Why Wickets in Overs 7-11 Decide Chases at Wankhede",
        category="ML Insight",
        teams=["IND", "ENG", "AUS"],
        players=["Kuldeep Yadav", "Adil Rashid", "Adam Zampa"],
        tags=["win probability", "middle overs", "wrist spin", "chase model", "analytics"],
        summary="Statistical state modelling across 420 T20 chases reveals a 14.8% average win-prob drop per middle-over wrist-spin wicket.",
        published_mins_ago=28,
        read_minutes=5,
        base_popularity=0.88,
    ),
    FeedItem(
        item_id="feed_03",
        title="Travis Head vs Jasprit Bumrah: The Powerplay Chess Match",
        category="Match Preview",
        teams=["AUS", "IND"],
        players=["Travis Head", "Jasprit Bumrah"],
        tags=["powerplay", "new ball", "left hand", "matchup", "yorker"],
        summary="Head strikes at 168.4 against pace overall, yet Bumrah's back-of-a-length angle cuts left-handers' boundary percentage by 9%.",
        published_mins_ago=45,
        read_minutes=3,
        base_popularity=0.95,
    ),
    FeedItem(
        item_id="feed_04",
        title="Heinrich Klaasen's Spin-Hitting Surge: 173.5 SR Breakdown",
        category="Player Form",
        teams=["SA", "ENG"],
        players=["Heinrich Klaasen", "Adil Rashid", "Liam Livingstone"],
        tags=["spin hitting", "middle overs", "power", "form", "south africa"],
        summary="Klaasen's back-foot depth against leg-spin has made him the highest-impact middle-order enforcer in global T20s.",
        published_mins_ago=62,
        read_minutes=4,
        base_popularity=0.85,
    ),
    FeedItem(
        item_id="feed_05",
        title="Live Alert: Pace-Off Variations Trending Up at MCG & Lord's",
        category="Live Alert",
        teams=["AUS", "ENG", "NZ"],
        players=["Pat Cummins", "Jofra Archer", "Lockie Ferguson"],
        tags=["cutters", "pace off", "economy", "mcg", "lords"],
        summary="Slow bouncers and wide-line cutters yielded a 6.95 economy across the last 8 night fixtures on larger outfields.",
        published_mins_ago=9,
        read_minutes=2,
        base_popularity=0.84,
    ),
    FeedItem(
        item_id="feed_06",
        title="England's Ultra-Aggressive Powerplay Template vs Pakistan's Swing Threat",
        category="Tactical Breakdown",
        teams=["ENG", "PAK"],
        players=["Phil Salt", "Jos Buttler", "Shaheen Afridi"],
        tags=["powerplay", "new ball swing", "opening", "england", "pakistan"],
        summary="Phil Salt and Jos Buttler push England's PP run rate to 9.55, but Shaheen Afridi's first-over inswinger carries a 31% dismissal edge.",
        published_mins_ago=75,
        read_minutes=4,
        base_popularity=0.89,
    ),
    FeedItem(
        item_id="feed_07",
        title="Fantasy & ML Watch: All-Rounder Dual-Impact Index for Spin Tracks",
        category="ML Insight",
        teams=["IND", "PAK", "NZ"],
        players=["Hardik Pandya", "Mitchell Santner", "Shadab Khan"],
        tags=["ml prediction", "all rounder", "chennai", "spin", "fantasy"],
        summary="Random Forest projections boost multi-phase all-rounders by +22% expected value on Chennai and Eden Gardens surfaces.",
        published_mins_ago=110,
        read_minutes=5,
        base_popularity=0.81,
    ),
    FeedItem(
        item_id="feed_08",
        title="Babar Azam & Mohammad Rizwan: Anchor Pacing in High-Total Chases",
        category="Player Form",
        teams=["PAK", "NZ"],
        players=["Babar Azam", "Mohammad Rizwan", "Fakhar Zaman"],
        tags=["chase", "strike rate", "anchor", "pakistan", "powerplay"],
        summary="When chasing 185+, Pakistan's win probability depends heavily on accelerating between overs 8 and 13 rather than holding wickets to 16.",
        published_mins_ago=135,
        read_minutes=4,
        base_popularity=0.79,
    ),
    FeedItem(
        item_id="feed_09",
        title="New Zealand's Quiet Efficiency: Santner & Ferguson Squeeze Phases",
        category="Tactical Breakdown",
        teams=["NZ", "SA"],
        players=["Mitchell Santner", "Lockie Ferguson", "Devon Conway"],
        tags=["economy", "squeeze", "middle overs", "new zealand", "bowling"],
        summary="Santner's 7.04 economy paired with Ferguson's 148 kph middle-overs burst gives NZ the lowest boundary concession in overs 7-15.",
        published_mins_ago=160,
        read_minutes=3,
        base_popularity=0.77,
    ),
    FeedItem(
        item_id="feed_10",
        title="Yashasvi Jaiswal vs Left-Arm Pace: Angle Adjustments Paying Off",
        category="Player Form",
        teams=["IND", "SA", "AUS"],
        players=["Yashasvi Jaiswal", "Marco Jansen", "Mitchell Starc"],
        tags=["opening", "left arm pace", "powerplay", "boundary", "india"],
        summary="Opening the stance by 8 degrees lifted Jaiswal's strike rate vs left-arm over-the-wicket pace from 134 to 167.",
        published_mins_ago=92,
        read_minutes=3,
        base_popularity=0.86,
    ),
    FeedItem(
        item_id="feed_11",
        title="IPL El Clasico: CSK's Chepauk Spin Squeeze vs MI's Powerplay Blitz",
        category="Tactical Breakdown",
        teams=["CSK", "MI"],
        players=["MS Dhoni", "Ravindra Jadeja", "Rohit Sharma", "Trent Boult"],
        tags=["ipl", "chepauk", "spin", "powerplay", "el clasico"],
        summary="Chennai's middle-over spin choke (7.55 econ) clashes with Mumbai's 9.35 RPO opening assault and Trent Boult's new-ball swing.",
        published_mins_ago=11,
        read_minutes=4,
        base_popularity=0.96,
    ),
    FeedItem(
        item_id="feed_12",
        title="Chinnaswamy 200+ Chases: Why Virat Kohli & Rajat Patidar Hold the Key for RCB",
        category="ML Insight",
        teams=["RCB", "KKR", "SRH"],
        players=["Virat Kohli", "Rajat Patidar", "Sunil Narine", "Andre Russell"],
        tags=["ipl", "chinnaswamy", "high scoring", "spin hitting", "ml insight"],
        summary="At Bengaluru's 202-par venue, RCB's middle-over acceleration against Sunil Narine & Varun Chakravarthy decides 68% of win-prob swings.",
        published_mins_ago=22,
        read_minutes=4,
        base_popularity=0.94,
    ),
    FeedItem(
        item_id="feed_13",
        title="IPL Powerplay Revolution: SRH & KKR Pushing 10+ RPO Templates",
        category="Live Alert",
        teams=["SRH", "KKR"],
        players=["Abhishek Sharma", "Sunil Narine", "Ishan Kishan"],
        tags=["ipl", "powerplay", "boundary rate", "sixes", "tempo"],
        summary="Abhishek Sharma and Sunil Narine have lifted first-6-overs scoring above 10.0 RPO on flat Indian decks.",
        published_mins_ago=35,
        read_minutes=3,
        base_popularity=0.91,
    ),
]


def get_players_by_team(team_code: str) -> List[PlayerProfile]:
    """Return all players belonging to a given team code."""
    return [p for p in PLAYERS if p.team == team_code]


def get_player_by_name(name: str) -> PlayerProfile | None:
    """Lookup a player by exact name."""
    for p in PLAYERS:
        if p.name == name:
            return p
    return None


TEAM_ALIASES: Dict[str, str] = {
    "india": "IND",
    "ind": "IND",
    "australia": "AUS",
    "aus": "AUS",
    "england": "ENG",
    "eng": "ENG",
    "south africa": "SA",
    "rsa": "SA",
    "sa": "SA",
    "new zealand": "NZ",
    "nz": "NZ",
    "pakistan": "PAK",
    "pak": "PAK",
    "sri lanka": "SL",
    "sl": "SL",
    "west indies": "WI",
    "wi": "WI",
    "bangladesh": "BAN",
    "ban": "BAN",
    "afghanistan": "AFG",
    "afg": "AFG",
    "ireland": "IRE",
    "ire": "IRE",
    "zimbabwe": "ZIM",
    "zim": "ZIM",
    "netherlands": "NED",
    "ned": "NED",
    "scotland": "SCO",
    "sco": "SCO",
    "usa": "USA",
    "united states": "USA",
    "canada": "CAN",
    "can": "CAN",
    "uganda": "UGA",
    "uga": "UGA",
    "mumbai indians": "MI",
    "chennai super kings": "CSK",
    "royal challengers bengaluru": "RCB",
    "royal challengers bangalore": "RCB",
    "kolkata knight riders": "KKR",
    "sunrisers hyderabad": "SRH",
    "rajasthan royals": "RR",
    "delhi capitals": "DC",
    "punjab kings": "PBKS",
    "gujarat titans": "GT",
    "lucknow super giants": "LSG",
}

_FALLBACK_PALETTE = [
    ("#38BDF8", "#0284C7"),
    ("#F59E0B", "#B45309"),
    ("#A855F7", "#6B21A8"),
    ("#EC4899", "#9D174D"),
    ("#14B8A6", "#0F766E"),
    ("#F97316", "#C2410C"),
]

_KNOWN_TEAM_COLORS: Dict[str, tuple[str, str]] = {
    "SL": ("#003580", "#FDB913"),
    "WI": ("#7B0041", "#F2A900"),
    "BAN": ("#006A4E", "#F42A41"),
    "AFG": ("#0057B7", "#D32011"),
    "IRE": ("#169B62", "#FF883E"),
    "ZIM": ("#D40000", "#FFD200"),
    "NED": ("#FF6600", "#21468B"),
    "SCO": ("#005EB8", "#4B2E83"),
    "USA": ("#002868", "#BF0A30"),
    "MI": ("#004BA0", "#D1AB3E"),
    "CSK": ("#F9CD05", "#1C3C8C"),
    "RCB": ("#EC1C24", "#2B2A29"),
    "KKR": ("#3A225D", "#B3A123"),
    "SRH": ("#F26522", "#000000"),
    "RR": ("#EA1A85", "#254AA5"),
    "DC": ("#004C93", "#EF1B23"),
    "PBKS": ("#ED1B24", "#A7A9AC"),
    "GT": ("#1B2133", "#B8860B"),
    "LSG": ("#0057E7", "#E65100"),
}

_RUNTIME_TEAMS: Dict[str, TeamProfile] = {}


def resolve_team_code(name_or_code: str, shortname: str | None = None) -> str:
    """Resolve an API team name or shortname to a clean uppercase team code."""
    raw = (name_or_code or "").strip()
    if raw.upper() in TEAMS:
        return raw.upper()
    if raw.lower() in TEAM_ALIASES:
        return TEAM_ALIASES[raw.lower()]
    if shortname:
        clean_short = "".join(ch for ch in shortname.upper() if ch.isalnum())[:5]
        if clean_short in TEAMS:
            return clean_short
        if clean_short.lower() in TEAM_ALIASES:
            return TEAM_ALIASES[clean_short.lower()]
        if clean_short:
            return clean_short
    words = [w for w in raw.replace("-", " ").split() if w.isalpha()]
    if len(words) >= 2:
        return "".join(w[0].upper() for w in words[:4])
    clean = "".join(ch for ch in raw.upper() if ch.isalnum())
    return (clean[:4] or "TEAM")


def register_team_name(code: str, full_name: str) -> TeamProfile:
    """Ensure a runtime TeamProfile exists for any non-catalog team returned by a live API."""
    norm_code = code.upper()
    if norm_code in TEAMS:
        return TEAMS[norm_code]
    if norm_code in _RUNTIME_TEAMS:
        return _RUNTIME_TEAMS[norm_code]

    colors = _KNOWN_TEAM_COLORS.get(
        norm_code,
        _FALLBACK_PALETTE[sum(ord(c) for c in norm_code) % len(_FALLBACK_PALETTE)],
    )
    prof = TeamProfile(
        code=norm_code,
        name=full_name or norm_code,
        primary_color=colors[0],
        secondary_color=colors[1],
        icc_rank=8,
        win_pct_last_12m=54.0,
        avg_first_innings=172.0,
        powerplay_rr=8.50,
        middle_rr=7.85,
        death_rr=10.40,
        powerplay_econ=7.85,
        middle_econ=7.75,
        death_econ=9.80,
        vs_pace_sr=138.0,
        vs_spin_sr=136.0,
        chase_win_pct=53.0,
        recent_form=["W", "L", "W", "L", "W"],
    )
    _RUNTIME_TEAMS[norm_code] = prof
    return prof


def get_team_profile(code_or_name: str, display_name: str | None = None) -> TeamProfile:
    """Return an existing TeamProfile or synthesize a balanced fallback profile."""
    raw = (code_or_name or "").strip()
    if raw.upper() in TEAMS:
        return TEAMS[raw.upper()]
    if raw.upper() in _RUNTIME_TEAMS:
        return _RUNTIME_TEAMS[raw.upper()]
    code = resolve_team_code(raw)
    if code in TEAMS:
        return TEAMS[code]
    return register_team_name(code, display_name or raw or code)


def get_venue_profile(venue_name: str) -> VenueProfile:
    """Return a matching VenueProfile from VENUES or a balanced dynamic fallback."""
    clean = (venue_name or "").strip()
    if clean in VENUES:
        return VENUES[clean]
    lower = clean.lower()
    for key, profile in VENUES.items():
        if profile.city.lower() in lower or key.split(",")[0].lower() in lower:
            return profile
    parts = [p.strip() for p in clean.split(",") if p.strip()]
    city = parts[-1] if len(parts) >= 2 else (clean or "Neutral Venue")
    return VenueProfile(
        name=clean or "International Cricket Ground",
        city=city,
        country="International",
        par_score=172,
        pitch_type="Balanced",
        pace_assist=0.54,
        spin_assist=0.46,
        chase_win_pct=52.0,
    )


def get_player_career_profile(player_id: str) -> Dict[str, object] | None:
    """Return expanded multi-format (Test, ODI, T20I, IPL) stats and records for a player."""
    p = next((item for item in PLAYERS if item.player_id == player_id or item.name.lower() == player_id.lower()), None)
    if p is None:
        return None
    team_prof = get_team_profile(p.team)
    is_ipl = team_prof.league == "IPL"
    is_bowl = p.role == "Bowler"

    def _fmt_row(fmt: str, mat_mult: float, avg_mult: float, sr_mult: float, wkt_mult: float) -> Dict[str, object]:
        matches = max(6, int(round(p.matches * mat_mult)))
        runs = max(35, int(round(matches * p.bat_avg * (0.72 if is_bowl else 0.92) * avg_mult)))
        avg = round(max(6.0, p.bat_avg * avg_mult), 1)
        sr = round(max(45.0, p.strike_rate * sr_mult), 1)
        wkts = int(round(matches * p.wickets_per_match * wkt_mult)) if p.wickets_per_match > 0 else 0
        econ = round(max(2.6, p.bowl_econ * (0.55 if fmt == "Test" else (0.78 if fmt == "ODI" else 1.0))), 2) if p.bowl_econ > 0 else 0.0
        hundreds = max(0, int(runs // 1150)) if not is_bowl else 0
        fifties = max(0, int(runs // 410)) if not is_bowl else 0
        hs = f"{min(218, int(45 + p.bat_avg * (2.6 if fmt == 'ODI' else (3.1 if fmt == 'Test' else 1.9))))}" if not is_bowl else f"{int(14 + p.bat_avg)}"
        best_bowl = f"{min(7, max(2, int(2 + p.wickets_per_match * 2.2)))}/{int(14 + econ * 2.1)}" if wkts > 0 else "—"
        return {
            "format": fmt,
            "matches": matches,
            "innings": max(4, matches - (2 if is_bowl else 1)),
            "runs": runs,
            "average": avg,
            "strike_rate": sr,
            "hundreds": hundreds,
            "fifties": fifties,
            "highest": hs,
            "wickets": wkts,
            "economy": econ,
            "best_bowling": best_bowl,
        }

    formats = [
        _fmt_row("Test", 0.48, 1.12, 0.46, 1.65),
        _fmt_row("ODI", 0.86, 1.18, 0.72, 1.25),
        _fmt_row("T20I", 1.0 if not is_ipl else 0.58, 1.0, 1.02, 1.0),
        _fmt_row("IPL", 1.0 if is_ipl else 0.76, 1.04, 1.06, 1.04),
    ]
    records = [
        f"Top boundary strike-rate vs Spin: {p.vs_spin_sr:.1f}" if not is_bowl else f"Economy rate: {p.bowl_econ:.2f} RPO",
        f"Peak strike-rate vs Pace: {p.vs_pace_sr:.1f}" if not is_bowl else f"Strike rate: {p.wickets_per_match:.2f} wkts/match",
        f"Last 5 innings runs: {', '.join(str(r) for r in p.recent_runs)}",
    ]
    return {
        "player_id": p.player_id,
        "name": p.name,
        "team": p.team,
        "team_name": team_prof.name,
        "team_color": team_prof.primary_color,
        "country": team_prof.home_city or team_prof.name,
        "role": p.role,
        "batting_style": p.batting_style,
        "bowling_style": p.bowling_style,
        "matches": p.matches,
        "bat_avg": p.bat_avg,
        "strike_rate": p.strike_rate,
        "boundary_pct": p.boundary_pct,
        "vs_pace_sr": p.vs_pace_sr,
        "vs_spin_sr": p.vs_spin_sr,
        "bowl_econ": p.bowl_econ,
        "wickets_per_match": p.wickets_per_match,
        "recent_runs": p.recent_runs,
        "recent_wickets": p.recent_wickets,
        "formats": formats,
        "records": records,
    }


def get_ipl_hub_data() -> Dict[str, object]:
    """Return structured IPL points table, schedule, caps, and team summaries."""
    points_table = [
        {"pos": 1, "code": "KKR", "team": "Kolkata Knight Riders", "m": 10, "w": 8, "l": 2, "nr": 0, "pts": 16, "nrr": "+1.428", "form": ["W", "W", "L", "W", "W"], "color": TEAMS["KKR"].primary_color},
        {"pos": 2, "code": "RCB", "team": "Royal Challengers Bengaluru", "m": 10, "w": 7, "l": 3, "nr": 0, "pts": 14, "nrr": "+0.914", "form": ["W", "W", "W", "L", "W"], "color": TEAMS["RCB"].primary_color},
        {"pos": 3, "code": "CSK", "team": "Chennai Super Kings", "m": 10, "w": 7, "l": 3, "nr": 0, "pts": 14, "nrr": "+0.762", "form": ["W", "W", "L", "W", "W"], "color": TEAMS["CSK"].primary_color},
        {"pos": 4, "code": "MI", "team": "Mumbai Indians", "m": 10, "w": 6, "l": 4, "nr": 0, "pts": 12, "nrr": "+0.540", "form": ["W", "L", "W", "W", "W"], "color": TEAMS["MI"].primary_color},
        {"pos": 5, "code": "SRH", "team": "Sunrisers Hyderabad", "m": 10, "w": 6, "l": 4, "nr": 0, "pts": 12, "nrr": "+0.391", "form": ["W", "L", "W", "W", "L"], "color": TEAMS["SRH"].primary_color},
        {"pos": 6, "code": "GT", "team": "Gujarat Titans", "m": 10, "w": 5, "l": 5, "nr": 0, "pts": 10, "nrr": "+0.115", "form": ["W", "W", "L", "W", "L"], "color": TEAMS["GT"].primary_color},
        {"pos": 7, "code": "RR", "team": "Rajasthan Royals", "m": 10, "w": 4, "l": 6, "nr": 0, "pts": 8, "nrr": "-0.184", "form": ["L", "W", "W", "L", "W"], "color": TEAMS["RR"].primary_color},
        {"pos": 8, "code": "DC", "team": "Delhi Capitals", "m": 10, "w": 3, "l": 7, "nr": 0, "pts": 6, "nrr": "-0.422", "form": ["W", "L", "W", "L", "W"], "color": TEAMS["DC"].primary_color},
        {"pos": 9, "code": "PBKS", "team": "Punjab Kings", "m": 10, "w": 2, "l": 8, "nr": 0, "pts": 4, "nrr": "-0.790", "form": ["L", "W", "L", "W", "W"], "color": TEAMS["PBKS"].primary_color},
        {"pos": 10, "code": "LSG", "team": "Lucknow Super Giants", "m": 10, "w": 2, "l": 8, "nr": 0, "pts": 4, "nrr": "-1.012", "form": ["L", "W", "L", "L", "W"], "color": TEAMS["LSG"].primary_color},
    ]
    orange_cap = [
        {"rank": 1, "player": "Virat Kohli", "team": "RCB", "matches": 10, "runs": 542, "avg": 60.2, "sr": 151.8, "fours": 48, "sixes": 24, "hs": "104*"},
        {"rank": 2, "player": "Ruturaj Gaikwad", "team": "CSK", "matches": 10, "runs": 498, "avg": 55.3, "sr": 146.4, "fours": 46, "sixes": 19, "hs": "98*"},
        {"rank": 3, "player": "Sai Sudharsan", "team": "GT", "matches": 10, "runs": 476, "avg": 52.9, "sr": 142.1, "fours": 49, "sixes": 12, "hs": "91"},
        {"rank": 4, "player": "Abhishek Sharma", "team": "SRH", "matches": 10, "runs": 448, "avg": 44.8, "sr": 186.7, "fours": 34, "sixes": 33, "hs": "89"},
        {"rank": 5, "player": "Nicholas Pooran", "team": "LSG", "matches": 10, "runs": 431, "avg": 47.9, "sr": 173.8, "fours": 28, "sixes": 31, "hs": "84*"},
    ]
    purple_cap = [
        {"rank": 1, "player": "Matheesha Pathirana", "team": "CSK", "matches": 10, "wickets": 19, "econ": 7.64, "avg": 15.2, "best": "4/21"},
        {"rank": 2, "player": "Varun Chakravarthy", "team": "KKR", "matches": 10, "wickets": 18, "econ": 7.18, "avg": 16.4, "best": "4/19"},
        {"rank": 3, "player": "Trent Boult", "team": "MI", "matches": 10, "wickets": 16, "econ": 8.05, "avg": 18.8, "best": "3/17"},
        {"rank": 4, "player": "Rashid Khan", "team": "GT", "matches": 10, "wickets": 15, "econ": 6.72, "avg": 17.9, "best": "3/14"},
        {"rank": 5, "player": "Arshdeep Singh", "team": "PBKS", "matches": 10, "wickets": 15, "econ": 8.62, "avg": 20.1, "best": "4/29"},
    ]
    most_sixes = [
        {"player": "Abhishek Sharma", "team": "SRH", "sixes": 33},
        {"player": "Nicholas Pooran", "team": "LSG", "sixes": 31},
        {"player": "Andre Russell", "team": "KKR", "sixes": 28},
        {"player": "Shivam Dube", "team": "CSK", "sixes": 26},
        {"player": "Virat Kohli", "team": "RCB", "sixes": 24},
    ]
    most_fours = [
        {"player": "Sai Sudharsan", "team": "GT", "fours": 49},
        {"player": "Virat Kohli", "team": "RCB", "fours": 48},
        {"player": "Ruturaj Gaikwad", "team": "CSK", "fours": 46},
        {"player": "KL Rahul", "team": "DC", "fours": 42},
        {"player": "Sanju Samson", "team": "RR", "fours": 39},
    ]
    schedule = [
        {"id": "csk_mi_chepauk", "match": "CSK vs MI", "venue": "MA Chidambaram, Chennai", "date": "LIVE NOW", "status": "LIVE"},
        {"id": "rcb_kkr_chinnaswamy", "match": "RCB vs KKR", "venue": "M. Chinnaswamy Stadium, Bengaluru", "date": "LIVE NOW", "status": "LIVE"},
        {"id": "upcoming_srh_rr", "match": "SRH vs RR", "venue": "Rajiv Gandhi Intl Stadium, Hyderabad", "date": "Tomorrow • 19:30 IST", "status": "UPCOMING"},
        {"id": "upcoming_gt_dc", "match": "GT vs DC", "venue": "Narendra Modi Stadium, Ahmedabad", "date": "23 Dec • 19:30 IST", "status": "UPCOMING"},
        {"id": "old_csk_gt_final", "match": "CSK vs GT (Final)", "venue": "Narendra Modi Stadium, Ahmedabad", "date": "Completed", "status": "COMPLETED"},
        {"id": "old_mi_rcb_wankhede", "match": "MI vs RCB", "venue": "Wankhede Stadium, Mumbai", "date": "Completed", "status": "COMPLETED"},
    ]
    teams_list = [
        {
            "code": t.code,
            "name": t.name,
            "city": t.home_city,
            "primary_color": t.primary_color,
            "secondary_color": t.secondary_color,
            "win_pct": t.win_pct_last_12m,
            "avg_first": t.avg_first_innings,
            "recent_form": t.recent_form,
            "squad": [{"player_id": p.player_id, "name": p.name, "role": p.role, "avg": p.bat_avg, "sr": p.strike_rate, "econ": p.bowl_econ} for p in get_players_by_team(t.code)],
        }
        for t in TEAMS.values()
        if t.league == "IPL"
    ]
    return {
        "points_table": points_table,
        "orange_cap": orange_cap,
        "purple_cap": purple_cap,
        "most_sixes": most_sixes,
        "most_fours": most_fours,
        "highest_scores": [
            {"player": "Virat Kohli", "team": "RCB", "score": "104* (56)", "vs": "RR"},
            {"player": "Ruturaj Gaikwad", "team": "CSK", "score": "98* (53)", "vs": "SRH"},
            {"player": "Sai Sudharsan", "team": "GT", "score": "91 (50)", "vs": "DC"},
        ],
        "best_bowling": [
            {"player": "Matheesha Pathirana", "team": "CSK", "figures": "4/21 (4.0)", "vs": "MI"},
            {"player": "Varun Chakravarthy", "team": "KKR", "figures": "4/19 (4.0)", "vs": "RCB"},
            {"player": "Arshdeep Singh", "team": "PBKS", "figures": "4/29 (4.0)", "vs": "LSG"},
        ],
        "schedule": schedule,
        "teams": teams_list,
    }


def get_world_cup_hub_data() -> Dict[str, object]:
    """Return ICC World Cup editions (Men's, Women's, T20, Qualifier Play-off, Upcoming)."""
    editions = [
        {
            "key": "qualifier_playoff",
            "title": "ICC CWC Qualifier Play-off 2026",
            "tag": "LIVE NOW",
            "host": "Nepal (Kathmandu)",
            "summary": "6-nation ICC Cricket World Cup Qualifier Play-off featuring Canada vs Uganda live at Mulpani.",
            "standings": [
                {"pos": 1, "code": "CAN", "team": "Canada", "m": 5, "w": 4, "l": 1, "pts": 8, "nrr": "+0.842"},
                {"pos": 2, "code": "UGA", "team": "Uganda", "m": 5, "w": 3, "l": 2, "pts": 6, "nrr": "+0.415"},
                {"pos": 3, "code": "IND", "team": "India A / Invitational", "m": 5, "w": 3, "l": 2, "pts": 6, "nrr": "+0.310"},
                {"pos": 4, "code": "NZ", "team": "New Zealand XI", "m": 5, "w": 2, "l": 3, "pts": 4, "nrr": "-0.195"},
            ],
            "fixtures": [
                {"match_id": "wc_playoff_can_uga", "match": "Canada vs Uganda (28th ODI)", "venue": "Mulpani Cricket Ground, Kathmandu", "status": "LIVE"},
                {"match_id": "ind_aus_wankhede", "match": "India vs Australia", "venue": "Wankhede Stadium, Mumbai", "status": "LIVE"},
                {"match_id": "eng_pak_lords", "match": "England vs Pakistan", "venue": "Lord's, London", "status": "LIVE"},
            ],
            "top_scorers": [
                {"player": "Navneet Dhaliwal", "team": "CAN", "runs": 284, "avg": 56.8, "sr": 102.4},
                {"player": "Riazat Ali Shah", "team": "UGA", "runs": 251, "avg": 50.2, "sr": 98.1},
                {"player": "Nicholas Kirton", "team": "CAN", "runs": 219, "avg": 43.8, "sr": 108.9},
            ],
            "top_wickets": [
                {"player": "Alpesh Ramjani", "team": "UGA", "wickets": 11, "econ": 4.21, "best": "4/22"},
                {"player": "Kaleem Sana", "team": "CAN", "wickets": 10, "econ": 4.68, "best": "3/19"},
                {"player": "Juma Miyagi", "team": "UGA", "wickets": 9, "econ": 4.85, "best": "3/28"},
            ],
        },
        {
            "key": "mens_cwc",
            "title": "Men's Cricket World Cup (ODI)",
            "tag": "ICC ODI",
            "host": "South Africa, Zimbabwe & Namibia (2027)",
            "summary": "14-team 50-over flagship tournament standings, top performers & historical title race.",
            "standings": [
                {"pos": 1, "code": "IND", "team": "India", "m": 9, "w": 8, "l": 1, "pts": 16, "nrr": "+1.940"},
                {"pos": 2, "code": "AUS", "team": "Australia", "m": 9, "w": 7, "l": 2, "pts": 14, "nrr": "+1.120"},
                {"pos": 3, "code": "SA", "team": "South Africa", "m": 9, "w": 7, "l": 2, "pts": 14, "nrr": "+1.045"},
                {"pos": 4, "code": "NZ", "team": "New Zealand", "m": 9, "w": 5, "l": 4, "pts": 10, "nrr": "+0.480"},
                {"pos": 5, "code": "PAK", "team": "Pakistan", "m": 9, "w": 4, "l": 5, "pts": 8, "nrr": "-0.112"},
                {"pos": 6, "code": "ENG", "team": "England", "m": 9, "w": 3, "l": 6, "pts": 6, "nrr": "-0.572"},
            ],
            "fixtures": [
                {"match_id": "ind_aus_wankhede", "match": "India vs Australia", "venue": "Wankhede Stadium, Mumbai", "status": "LIVE"},
                {"match_id": "sa_nz_newlands", "match": "South Africa vs New Zealand", "venue": "Newlands, Cape Town", "status": "LIVE"},
                {"match_id": "old_ind_pak_mcg", "match": "India vs Pakistan (Classic)", "venue": "MCG, Melbourne", "status": "COMPLETED"},
            ],
            "top_scorers": [
                {"player": "Shubman Gill", "team": "IND", "runs": 612, "avg": 68.0, "sr": 104.2},
                {"player": "Travis Head", "team": "AUS", "runs": 545, "avg": 60.5, "sr": 124.8},
                {"player": "Quinton de Kock", "team": "SA", "runs": 518, "avg": 57.5, "sr": 108.1},
            ],
            "top_wickets": [
                {"player": "Jasprit Bumrah", "team": "IND", "wickets": 21, "econ": 4.12, "best": "5/24"},
                {"player": "Adam Zampa", "team": "AUS", "wickets": 20, "econ": 5.18, "best": "4/31"},
                {"player": "Shaheen Afridi", "team": "PAK", "wickets": 18, "econ": 5.44, "best": "4/35"},
            ],
        },
        {
            "key": "womens_wc",
            "title": "Women's Cricket World Cup",
            "tag": "ICC WOMEN",
            "host": "India & Global Series",
            "summary": "Women's World Cup standings, star performances, and Australia/India/England fixtures.",
            "standings": [
                {"pos": 1, "code": "AUS", "team": "Australia Women", "m": 7, "w": 6, "l": 1, "pts": 12, "nrr": "+1.340"},
                {"pos": 2, "code": "IND", "team": "India Women", "m": 7, "w": 5, "l": 2, "pts": 10, "nrr": "+0.820"},
                {"pos": 3, "code": "ENG", "team": "England Women", "m": 7, "w": 5, "l": 2, "pts": 10, "nrr": "+0.640"},
                {"pos": 4, "code": "SA", "team": "South Africa Women", "m": 7, "w": 4, "l": 3, "pts": 8, "nrr": "+0.185"},
            ],
            "fixtures": [
                {"match_id": "upcoming_ind_aus_w", "match": "India Women vs Australia Women", "venue": "Wankhede Stadium, Mumbai", "status": "UPCOMING"},
            ],
            "top_scorers": [
                {"player": "Smriti Mandhana", "team": "IND", "runs": 428, "avg": 61.1, "sr": 96.4},
                {"player": "Alyssa Healy", "team": "AUS", "runs": 402, "avg": 57.4, "sr": 104.2},
                {"player": "Nat Sciver-Brunt", "team": "ENG", "runs": 389, "avg": 55.5, "sr": 93.8},
            ],
            "top_wickets": [
                {"player": "Sophie Ecclestone", "team": "ENG", "wickets": 16, "econ": 3.85, "best": "4/18"},
                {"player": "Megan Schutt", "team": "AUS", "wickets": 14, "econ": 4.24, "best": "3/21"},
                {"player": "Deepti Sharma", "team": "IND", "wickets": 13, "econ": 4.10, "best": "3/25"},
            ],
        },
        {
            "key": "t20_wc",
            "title": "ICC Men's T20 World Cup",
            "tag": "T20 WORLD CUP",
            "host": "India & Sri Lanka",
            "summary": "Super 8 groups, net run rate battle, and explosive T20 World Cup highlights.",
            "standings": [
                {"pos": 1, "code": "IND", "team": "India", "m": 6, "w": 6, "l": 0, "pts": 12, "nrr": "+2.104"},
                {"pos": 2, "code": "ENG", "team": "England", "m": 6, "w": 4, "l": 2, "pts": 8, "nrr": "+0.920"},
                {"pos": 3, "code": "SA", "team": "South Africa", "m": 6, "w": 4, "l": 2, "pts": 8, "nrr": "+0.680"},
                {"pos": 4, "code": "AUS", "team": "Australia", "m": 6, "w": 3, "l": 3, "pts": 6, "nrr": "+0.410"},
            ],
            "fixtures": [
                {"match_id": "eng_pak_lords", "match": "England vs Pakistan", "venue": "Lord's, London", "status": "LIVE"},
                {"match_id": "sa_nz_newlands", "match": "South Africa vs New Zealand", "venue": "Newlands, Cape Town", "status": "LIVE"},
            ],
            "top_scorers": [
                {"player": "Suryakumar Yadav", "team": "IND", "runs": 312, "avg": 52.0, "sr": 171.4},
                {"player": "Phil Salt", "team": "ENG", "runs": 286, "avg": 47.6, "sr": 168.2},
                {"player": "Heinrich Klaasen", "team": "SA", "runs": 264, "avg": 44.0, "sr": 161.9},
            ],
            "top_wickets": [
                {"player": "Jasprit Bumrah", "team": "IND", "wickets": 15, "econ": 5.42, "best": "3/14"},
                {"player": "Jofra Archer", "team": "ENG", "wickets": 13, "econ": 7.12, "best": "3/22"},
                {"player": "Mitchell Santner", "team": "NZ", "wickets": 12, "econ": 6.65, "best": "3/18"},
            ],
        },
        {
            "key": "upcoming_wc",
            "title": "Upcoming ICC World Cups (2027 – 2031)",
            "tag": "ROADMAP",
            "host": "Global Hosts",
            "summary": "Future World Cup calendar, qualification pathways, and participating teams.",
            "standings": [],
            "fixtures": [
                {"match_id": "upcoming_cwc27", "match": "ICC Men's Cricket World Cup 2027", "venue": "South Africa, Zimbabwe & Namibia", "status": "Oct–Nov 2027"},
                {"match_id": "upcoming_t20wc28", "match": "ICC Men's T20 World Cup 2028", "venue": "Australia & New Zealand", "status": "Oct–Nov 2028"},
                {"match_id": "upcoming_cwc31", "match": "ICC Men's Cricket World Cup 2031", "venue": "India & Bangladesh", "status": "Oct–Nov 2031"},
            ],
            "top_scorers": [],
            "top_wickets": [],
        },
    ]
    squads = {
        code: [
            {"player_id": p.player_id, "name": p.name, "role": p.role, "avg": p.bat_avg, "sr": p.strike_rate, "econ": p.bowl_econ}
            for p in get_players_by_team(code)
        ]
        for code in ("IND", "AUS", "ENG", "SA", "NZ", "PAK", "CAN", "UGA")
    }
    return {"editions": editions, "squads": squads}
