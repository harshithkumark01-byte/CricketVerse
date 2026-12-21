"""Official cricket video highlights (YouTube RSS), broadcaster directory, and match moment replay."""

from dataclasses import dataclass
import json
import re
from typing import Dict, List, Optional, Tuple
import xml.etree.ElementTree as ET
import requests

from src.simulator.live_engine import MatchState

YOUTUBE_RSS_URL = "https://www.youtube.com/feeds/videos.xml"

OFFICIAL_CHANNELS: List[Dict[str, str]] = [
    {"id": "UCl23mvQ3321L7zO6JyzhVmg", "name": "Mumbai Indians (IPL)", "league": "IPL"},
    {"id": "UC2J_VKrAzOEJuQvFFtj3KUw", "name": "Chennai Super Kings (IPL)", "league": "IPL"},
    {"id": "UCt2JXOLNxqry7B_4rRZME3Q", "name": "ICC Official", "league": "INTL"},
    {"id": "UCkBY0aHJP9BwjZLDYxAQrKg", "name": "Cricket Australia", "league": "INTL"},
    {"id": "UCz1D0n02BR3t51KuBOPmfTQ", "name": "England Cricket (ECB)", "league": "INTL"},
]

OFFICIAL_BROADCASTERS: List[Dict[str, str]] = [
    {
        "name": "JioHotstar Live Cricket Videos",
        "region": "India • Live Cricket & Streams",
        "url": "https://www.hotstar.com/in/sports/cricket",
        "note": "Watch live cricket match broadcasts, multi-cam streams, and live video feeds on JioHotstar.",
    },
    {
        "name": "JioHotstar Cricket Highlights",
        "region": "India • Full Match Highlights & Replays",
        "url": "https://www.hotstar.com/in/sports/cricket/highlights",
        "note": "Dedicated JioHotstar cricket highlights hub for IPL & international match recaps and super overs.",
    },
    {
        "name": "JioHotstar TATA IPL Hub",
        "region": "India • TATA IPL Videos & Replays",
        "url": "https://www.hotstar.com/in/sports/cricket/tata-ipl/1260168670",
        "note": "Dedicated TATA IPL live matches, highlights, and franchise replays on JioHotstar.",
    },
    {
        "name": "ICC.tv Official Live & Replays",
        "region": "Global • World Cup Play-offs & ICC Events",
        "url": "https://www.icc-cricket.com/videos",
        "note": "Official live video streams, replays & extended highlights for ICC World Cup Qualifier Play-offs.",
    },
    {
        "name": "FanCode Live Cricket (India Official)",
        "region": "India • CWC Qualifier Play-off & Series",
        "url": "https://www.fancode.com/cricket",
        "note": "Official live video streaming for ICC World Cup Qualifier Play-offs & international series in India.",
    },
    {
        "name": "IPL Official Match Highlights (IPLT20)",
        "region": "Global • IPL T20",
        "url": "https://www.iplt20.com/videos/highlights",
        "note": "Official BCCI full IPL match highlights, top knocks, and fall-of-wickets packages.",
    },
]

_HIGHLIGHT_KEYWORDS = (
    "highlight",
    "extended",
    "full match",
    "innings",
    "wickets",
    "minutes",
    "thriller",
    "super over",
    "recap",
    "day ",
    "vs",
    " v ",
)


@dataclass
class VideoHighlight:
    video_id: str
    title: str
    channel_name: str
    league: str
    published_at: str
    url: str
    thumbnail_url: str
    summary: str = ""


def extract_youtube_id(url: str) -> Optional[str]:
    """Extract a YouTube video ID from watch, youtu.be, live, embed, or shorts URLs."""
    text = (url or "").strip()
    if not text:
        return None
    patterns = [
        r"(?:v=|/embed/|/live/|/shorts/|youtu\.be/)([A-Za-z0-9_-]{11})",
        r"^([A-Za-z0-9_-]{11})$",
    ]
    for pat in patterns:
        m = re.search(pat, text)
        if m:
            return m.group(1)
    return None


def is_hls_url(url: str) -> bool:
    """Return True when URL points to an HLS (.m3u8) live stream."""
    clean = (url or "").strip().lower().split("?")[0]
    return clean.endswith(".m3u8")


def _is_short_entry(link_href: str, title: str, summary: str) -> bool:
    """Return True if a YouTube entry is a Short / vertical reel rather than a full video."""
    href_l = (link_href or "").lower()
    if "/shorts/" in href_l:
        return True
    blob = f"{title} {summary}".lower()
    return "#short" in blob or "#shorts" in blob or "youtube shorts" in blob


def parse_youtube_rss(
    xml_text: str,
    channel_name: str,
    league: str,
    limit: int = 10,
) -> List[VideoHighlight]:
    """Parse a YouTube Atom RSS feed into long-form VideoHighlight objects (excluding Shorts)."""
    if not xml_text:
        return []
    ns = {
        "atom": "http://www.w3.org/2005/Atom",
        "yt": "http://www.youtube.com/xml/schemas/2015",
        "media": "http://search.yahoo.com/mrss/",
    }
    root = ET.fromstring(xml_text)
    items: List[VideoHighlight] = []
    for entry in root.findall("atom:entry", ns):
        vid_el = entry.find("yt:videoId", ns)
        title_el = entry.find("atom:title", ns)
        pub_el = entry.find("atom:published", ns)
        link_el = entry.find("atom:link", ns)
        desc_el = entry.find("media:group/media:description", ns)
        if vid_el is None or not vid_el.text:
            continue
        vid = vid_el.text.strip()
        title = (title_el.text if title_el is not None and title_el.text else "Cricket Highlight").strip()
        published = (pub_el.text if pub_el is not None and pub_el.text else "")[:10]
        href = link_el.attrib.get("href", "") if link_el is not None else ""
        summary = (desc_el.text if desc_el is not None and desc_el.text else "").strip().splitlines()[0][:160] if desc_el is not None and desc_el.text else ""
        if _is_short_entry(href, title, summary):
            continue
        items.append(
            VideoHighlight(
                video_id=vid,
                title=title,
                channel_name=channel_name,
                league=league,
                published_at=published,
                url=f"https://www.youtube.com/watch?v={vid}",
                thumbnail_url=f"https://i.ytimg.com/vi/{vid}/hqdefault.jpg",
                summary=summary,
            )
        )
        if len(items) >= limit:
            break
    return items


def _long_form_playlist_id(channel_id: str) -> str:
    """Convert YouTube channel ID (UC...) to its long-form-only playlist ID (UULF...)."""
    if channel_id.startswith("UC") and len(channel_id) > 2:
        return "UULF" + channel_id[2:]
    return ""


def fetch_cricket_highlights(
    league_filter: str = "ALL",
    search_query: str = "",
    limit_per_channel: int = 6,
    timeout: int = 8,
) -> Tuple[List[VideoHighlight], Optional[str]]:
    """Fetch full-length official cricket videos & highlights (no Shorts) from YouTube RSS."""
    norm_league = (league_filter or "ALL").upper()
    channels = [
        ch
        for ch in OFFICIAL_CHANNELS
        if norm_league == "ALL" or ch["league"] == norm_league
    ]
    if not channels:
        channels = OFFICIAL_CHANNELS

    collected: List[VideoHighlight] = []
    errors: List[str] = []
    for ch in channels:
        pl_id = _long_form_playlist_id(ch["id"])
        params = {"playlist_id": pl_id} if pl_id else {"channel_id": ch["id"]}
        try:
            resp = requests.get(
                YOUTUBE_RSS_URL,
                params=params,
                timeout=timeout,
            )
            resp.raise_for_status()
            collected.extend(
                parse_youtube_rss(
                    resp.text,
                    channel_name=ch["name"],
                    league=ch["league"],
                    limit=limit_per_channel,
                )
            )
        except Exception as exc:
            errors.append(f"{ch['name']}: {exc}")

    q = (search_query or "").strip().lower()
    if q:
        terms = [t for t in q.split() if len(t) >= 2]
        if terms:
            matched = [
                v
                for v in collected
                if any(t in v.title.lower() or t in v.channel_name.lower() or t in v.summary.lower() for t in terms)
            ]
            if matched:
                collected = matched

    # Prioritize highlight-style long-form videos first, then sort newest first
    def _highlight_rank(v: VideoHighlight) -> tuple[int, str]:
        blob = f"{v.title} {v.summary}".lower()
        is_hl = 1 if any(kw in blob for kw in _HIGHLIGHT_KEYWORDS) else 0
        return (is_hl, v.published_at)

    collected.sort(key=_highlight_rank, reverse=True)
    err_msg = None
    if not collected and errors:
        err_msg = f"Could not load online highlight feeds ({errors[0]}). Official JioHotstar / IPLT20 / ICC.tv links remain available."
    return collected, err_msg


VIDEO_CATEGORIES: List[str] = [
    "All",
    "Match highlights",
    "Full match highlights",
    "Short highlights",
    "Best sixes",
    "Best fours",
    "Best wickets",
    "Best catches",
    "Player performances",
    "World Cup highlights",
    "IPL highlights",
    "Previous tournament highlights",
]


def classify_video_meta(video: VideoHighlight) -> Dict[str, str]:
    """Assign CRICKETVERSE category & estimated duration label to a video item."""
    blob = f"{video.title} {video.summary} {video.channel_name}".lower()
    if "six" in blob:
        cat = "Best sixes"
    elif "four" in blob or "boundary" in blob or "boundaries" in blob:
        cat = "Best fours"
    elif "wicket" in blob or "hat-trick" in blob or "bowling" in blob:
        cat = "Best wickets"
    elif "catch" in blob or "fielding" in blob:
        cat = "Best catches"
    elif "extended" in blob or "full match" in blob or "day " in blob:
        cat = "Full match highlights"
    elif "world cup" in blob or "icc" in blob or "champions trophy" in blob:
        cat = "World Cup highlights"
    elif video.league == "IPL" or "ipl" in blob:
        cat = "IPL highlights"
    elif any(k in blob for k in ("century", "hundred", "ton", "50", "knock", "innings")):
        cat = "Player performances"
    elif any(k in blob for k in ("1996", "2003", "2011", "2019", "2023", "classic", "retro")):
        cat = "Previous tournament highlights"
    elif "highlight" in blob or "recap" in blob or "thriller" in blob:
        cat = "Match highlights"
    else:
        cat = "Short highlights"

    dur = "14:20" if cat in ("Full match highlights", "World Cup highlights", "Previous tournament highlights") else ("08:45" if "highlight" in cat.lower() else "05:30")
    return {"category": cat, "duration": dur}


_CRICKET_LIVE_TERMS = (
    "cricket",
    "odi",
    "t20",
    "test match",
    "ipl",
    "world cup",
    "qualifier",
    "playoff",
    "play-off",
    "innings",
    "bbl",
    "icc",
    "cric",
)

_NON_CRICKET_BLOCKLIST = (
    "news18",
    "aaj tak",
    "abp news",
    "ndtv",
    "al jazeera",
    "bbc news",
    "cnn",
    "republic",
    "india tv",
    "zee news",
    "times now",
    "wion",
    "stock market",
    "nifty",
    "election",
)


def parse_youtube_live_search(
    html_text: str,
    league: str = "INTL",
    limit: int = 5,
    extra_terms: Optional[List[str]] = None,
) -> List[VideoHighlight]:
    """Extract live cricket YouTube stream entries from a YouTube live search page."""
    if not html_text:
        return []
    m = re.search(r"var ytInitialData = (\{.*?\});</script>", html_text)
    if not m:
        return []
    try:
        data = json.loads(m.group(1))
    except json.JSONDecodeError:
        return []

    items: List[VideoHighlight] = []
    seen_ids = set()
    team_terms = tuple(t.lower() for t in (extra_terms or []) if len(t.strip()) >= 3)

    def _walk(node: object) -> None:
        if len(items) >= limit:
            return
        if isinstance(node, dict):
            if "videoRenderer" in node:
                vr = node["videoRenderer"]
                vid = (vr.get("videoId") or "").strip()
                title = "".join(t.get("text", "") for t in vr.get("title", {}).get("runs", [])).strip()
                chan = "".join(t.get("text", "") for t in vr.get("ownerText", {}).get("runs", [])).strip() or "YouTube Live"
                if vid and vid not in seen_ids and not _is_short_entry("", title, ""):
                    blob = f"{title} {chan}".lower()
                    if any(blk in blob for blk in _NON_CRICKET_BLOCKLIST):
                        return
                    has_cricket = any(term in blob for term in _CRICKET_LIVE_TERMS)
                    has_team_match = " vs " in blob and any(t in blob for t in team_terms)
                    if has_cricket or has_team_match:
                        seen_ids.add(vid)
                        items.append(
                            VideoHighlight(
                                video_id=vid,
                                title=title or "Live Cricket Stream",
                                channel_name=chan,
                                league=league,
                                published_at="LIVE NOW",
                                url=f"https://www.youtube.com/watch?v={vid}",
                                thumbnail_url=f"https://i.ytimg.com/vi/{vid}/hqdefault.jpg",
                                summary="YouTube Live match stream / audio commentary",
                            )
                        )
                return
            for v in node.values():
                _walk(v)
        elif isinstance(node, list):
            for v in node:
                _walk(v)

    _walk(data)
    return items


def fetch_live_youtube_streams(
    query: str,
    league: str = "INTL",
    limit: int = 5,
    timeout: int = 8,
    extra_terms: Optional[List[str]] = None,
) -> Tuple[List[VideoHighlight], Optional[str]]:
    """Search YouTube Live (`sp=EgJAAQ==`) for active cricket streams matching `query`."""
    q = (query or "cricket live match").strip()
    try:
        resp = requests.get(
            "https://www.youtube.com/results",
            params={"search_query": q, "sp": "EgJAAQ=="},
            headers={"User-Agent": "Mozilla/5.0"},
            timeout=timeout,
        )
        resp.raise_for_status()
        streams = parse_youtube_live_search(resp.text, league=league, limit=limit, extra_terms=extra_terms)
        return streams, None
    except Exception as exc:
        return [], f"Live stream lookup unavailable ({exc})."


NEWS_CATEGORIES: List[str] = [
    "All",
    "Latest",
    "IPL Updates",
    "World Cup Updates",
    "Transfers & Squads",
    "Injury Updates",
    "Match Previews",
    "Match Analysis",
]


def _classify_news_category(title: str, summary: str) -> str:
    blob = f"{title} {summary}".lower()
    if any(k in blob for k in ("injur", "niggle", "ruled out", "fitness", "rehab")):
        return "Injury Updates"
    if any(k in blob for k in ("transfer", "auction", "squad", "retained", "signed", "announced")):
        return "Transfers & Squads"
    if any(k in blob for k in ("preview", "likely xi", "head-to-head", "pitch report")):
        return "Match Previews"
    if any(k in blob for k in ("ipl", "csk", "mi ", "rcb", "kkr", "srh", "gt ", "lsg", "pbks")):
        return "IPL Updates"
    if any(k in blob for k in ("world cup", "icc", "qualifier", "play-off", "playoff")):
        return "World Cup Updates"
    if any(k in blob for k in ("tactical", "analysis", "economy", "strike rate", "why ")):
        return "Match Analysis"
    return "Latest"


def fetch_cricket_news(category: str = "All", limit: int = 16, timeout: int = 6) -> List[Dict[str, str]]:
    """Fetch live cricket RSS headlines (ESPNcricinfo / Google News) merged with curated fallback items."""
    from src.data.cricket_data import FEED_ITEMS

    articles: List[Dict[str, str]] = []
    rss_urls = [
        ("ESPNcricinfo", "https://www.espncricinfo.com/rss/content/story/feeds/0.xml"),
        ("Google Cricket", "https://news.google.com/rss/search?q=cricket+IPL+World+Cup&hl=en-IN&gl=IN&ceid=IN:en"),
    ]
    for source_name, rss_url in rss_urls:
        if len(articles) >= limit:
            break
        try:
            resp = requests.get(rss_url, headers={"User-Agent": "Mozilla/5.0"}, timeout=timeout)
            resp.raise_for_status()
            root = ET.fromstring(resp.text)
            for item in root.findall(".//item")[:8]:
                title = (item.findtext("title") or "").strip()
                link = (item.findtext("link") or "").strip()
                pub = (item.findtext("pubDate") or "Today")[:16]
                desc = re.sub(r"<[^>]+>", "", (item.findtext("description") or "")).strip()[:220]
                if not title:
                    continue
                cat = _classify_news_category(title, desc)
                articles.append(
                    {
                        "id": f"rss_{abs(hash(title))}",
                        "title": title,
                        "summary": desc or f"Latest live coverage via {source_name}.",
                        "category": cat,
                        "source": source_name,
                        "published": pub,
                        "url": link,
                        "breaking": "true" if ("live" in title.lower() or "world cup" in title.lower() or "ipl" in title.lower()) else "false",
                    }
                )
        except Exception:
            continue

    for fi in FEED_ITEMS:
        cat = _classify_news_category(fi.title, fi.summary)
        articles.append(
            {
                "id": fi.item_id,
                "title": fi.title,
                "summary": fi.summary,
                "category": cat,
                "source": "CRICKETVERSE Desk",
                "published": f"{fi.published_mins_ago}m ago",
                "url": "",
                "breaking": "true" if fi.category == "Live Alert" else "false",
            }
        )

    if category and category != "All":
        filtered = [a for a in articles if a["category"] == category]
        if filtered:
            articles = filtered
    return articles[:limit]


def extract_key_moments(match: MatchState) -> List[Dict[str, object]]:
    """Extract high-impact wickets, sixes, fours, and win-prob swings from a MatchState."""
    moments: List[Dict[str, object]] = []
    events = match.ball_log
    for idx, ev in enumerate(events):
        prev_wp_a = events[idx + 1].win_prob_a if idx + 1 < len(events) else ev.win_prob_a
        wp_swing = round(ev.win_prob_a - prev_wp_a, 1)
        is_big_moment = ev.is_wicket or ev.is_six or ev.is_four or abs(wp_swing) >= 3.0
        if not is_big_moment:
            continue
        tag = "WICKET" if ev.is_wicket else ("SIX" if ev.is_six else ("FOUR" if ev.is_four else "SWING"))
        moments.append(
            {
                "over_ball": f"Inn {ev.innings} • {ev.over_ball}",
                "tag": tag,
                "batter": ev.batter,
                "bowler": ev.bowler,
                "commentary": ev.commentary,
                "wp_swing": wp_swing,
                "win_prob_a": ev.win_prob_a,
            }
        )
    return moments[:12]
