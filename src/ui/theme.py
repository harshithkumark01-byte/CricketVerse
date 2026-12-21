"""Light and Dark broadcast theme tokens and CSS generator for Sports Live."""

from typing import Dict

THEME_TOKENS: Dict[str, Dict[str, str]] = {
    "Light": {
        "bg": "#F8FAFC",
        "app_gradient": (
            "radial-gradient(ellipse 85% 45% at 50% -10%, rgba(16, 185, 129, 0.14), transparent 60%), "
            "radial-gradient(ellipse 65% 35% at 92% 8%, rgba(59, 130, 246, 0.10), transparent 55%), "
            "#F8FAFC"
        ),
        "header_bg": "rgba(248, 250, 252, 0.90)",
        "header_border": "rgba(226, 232, 240, 0.7)",
        "sidebar_bg": "#FFFFFF",
        "sidebar_border": "#E2E8F0",
        "card_bg": "#FFFFFF",
        "hero_bg": "linear-gradient(135deg, #FFFFFF 0%, #F1F5F9 100%)",
        "welcome_bg": "linear-gradient(135deg, #FFFFFF 0%, #ECFDF5 55%, #EFF6FF 100%)",
        "tourn_ipl_bg": "linear-gradient(180deg, #EFF6FF 0%, #FFFFFF 36%)",
        "tourn_wc_bg": "linear-gradient(180deg, #ECFDF5 0%, #FFFFFF 36%)",
        "feature_bg": "rgba(255, 255, 255, 0.88)",
        "border": "#E2E8F0",
        "border_strong": "#CBD5E1",
        "text": "#0F172A",
        "muted": "#475569",
        "subtle": "#64748B",
        "accent": "#059669",
        "accent_soft": "#ECFDF5",
        "accent_fg": "#047857",
        "accent_border": "#6EE7B7",
        "brand_grad": "linear-gradient(90deg, #0F172A 0%, #059669 100%)",
        "shadow": "0 4px 16px rgba(15, 23, 42, 0.05)",
        "hero_shadow": "0 10px 28px rgba(15, 23, 42, 0.07)",
        "live_bg": "#FEE2E2",
        "live_fg": "#B91C1C",
        "live_border": "#FCA5A5",
        "done_bg": "#D1FAE5",
        "done_fg": "#047857",
        "done_border": "#6EE7B7",
        "league_bg": "#FEF3C7",
        "league_fg": "#B45309",
        "league_border": "#FCD34D",
        "dot_bg": "#E2E8F0",
        "dot_fg": "#334155",
        "run_bg": "#FFFFFF",
        "run_fg": "#0F172A",
        "wp_track": "#E2E8F0",
        "plotly_template": "plotly_white",
        "plot_bg": "#FFFFFF",
        "grid_color": "#E2E8F0",
        "axis_grid_soft": "#F1F5F9",
        "radar_tick": "#64748B",
    },
    "Dark": {
        "bg": "#070B14",
        "app_gradient": (
            "radial-gradient(ellipse 80% 45% at 50% -10%, rgba(16, 185, 129, 0.14), transparent 60%), "
            "radial-gradient(ellipse 60% 35% at 90% 10%, rgba(59, 130, 246, 0.08), transparent 55%), "
            "#070B14"
        ),
        "header_bg": "rgba(7, 11, 20, 0.84)",
        "header_border": "rgba(148, 163, 184, 0.16)",
        "sidebar_bg": "#0B1220",
        "sidebar_border": "rgba(148, 163, 184, 0.14)",
        "card_bg": "#111827",
        "hero_bg": "linear-gradient(135deg, rgba(17, 24, 39, 0.96) 0%, rgba(30, 41, 59, 0.90) 100%)",
        "welcome_bg": "linear-gradient(135deg, #111827 0%, #064E3B 55%, #1E293B 100%)",
        "tourn_ipl_bg": "linear-gradient(180deg, rgba(37, 99, 235, 0.18) 0%, #111827 36%)",
        "tourn_wc_bg": "linear-gradient(180deg, rgba(16, 185, 129, 0.18) 0%, #111827 36%)",
        "feature_bg": "rgba(15, 23, 42, 0.78)",
        "border": "rgba(148, 163, 184, 0.18)",
        "border_strong": "rgba(148, 163, 184, 0.28)",
        "text": "#F8FAFC",
        "muted": "#CBD5E1",
        "subtle": "#94A3B8",
        "accent": "#34D399",
        "accent_soft": "rgba(16, 185, 129, 0.18)",
        "accent_fg": "#34D399",
        "accent_border": "rgba(16, 185, 129, 0.45)",
        "brand_grad": "linear-gradient(90deg, #F8FAFC 0%, #34D399 100%)",
        "shadow": "0 6px 20px rgba(0, 0, 0, 0.25)",
        "hero_shadow": "0 14px 36px rgba(0, 0, 0, 0.38)",
        "live_bg": "rgba(239, 68, 68, 0.18)",
        "live_fg": "#FCA5A5",
        "live_border": "rgba(239, 68, 68, 0.45)",
        "done_bg": "rgba(16, 185, 129, 0.18)",
        "done_fg": "#34D399",
        "done_border": "rgba(16, 185, 129, 0.45)",
        "league_bg": "rgba(245, 158, 11, 0.18)",
        "league_fg": "#FCD34D",
        "league_border": "rgba(245, 158, 11, 0.38)",
        "dot_bg": "#334155",
        "dot_fg": "#CBD5E1",
        "run_bg": "#1E293B",
        "run_fg": "#F8FAFC",
        "wp_track": "#0F172A",
        "plotly_template": "plotly_dark",
        "plot_bg": "rgba(15, 23, 42, 0.65)",
        "grid_color": "rgba(148, 163, 184, 0.12)",
        "axis_grid_soft": "rgba(148, 163, 184, 0.06)",
        "radar_tick": "#94A3B8",
    },
}


def get_theme_tokens(theme_name: str) -> Dict[str, str]:
    """Return color tokens for Light or Dark mode."""
    return THEME_TOKENS.get(theme_name, THEME_TOKENS["Light"])


def readable_team_color(hex_color: str, theme_name: str = "Light") -> str:
    """Ensure team accent colors remain crisp and readable on the active background."""
    upper = (hex_color or "").upper()
    if theme_name == "Dark":
        dark_overrides = {"#01411C": "#22C55E", "#004BA0": "#60A5FA", "#1B2133": "#38BDF8", "#3A225D": "#A78BFA"}
        return dark_overrides.get(upper, hex_color or "#34D399")
    light_overrides = {
        "#E5E7EB": "#334155",
        "#F9CD05": "#B45309",
        "#FFD100": "#D97706",
        "#38BDF8": "#0284C7",
    }
    return light_overrides.get(upper, hex_color or "#059669")


def build_theme_css(theme_name: str = "Light") -> str:
    """Generate complete Streamlit CSS for Light or Dark mode."""
    t = get_theme_tokens(theme_name)
    return f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@500;700&display=swap');

    html, body, [class*="css"] {{
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
        color: {t["text"]};
    }}
    .stApp {{
        background: {t["app_gradient"]};
        color: {t["text"]};
    }}
    .block-container {{
        padding-top: 4.35rem;
        padding-bottom: 2.5rem;
        max-width: 1380px;
    }}
    header[data-testid="stHeader"] {{
        background: {t["header_bg"]};
        backdrop-filter: blur(8px);
        border-bottom: 1px solid {t["header_border"]};
    }}
    section[data-testid="stSidebar"] {{
        background: {t["sidebar_bg"]};
        border-right: 1px solid {t["sidebar_border"]};
        color: {t["text"]};
    }}
    section[data-testid="stSidebar"] label,
    section[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p,
    section[data-testid="stSidebar"] [data-testid="stCaptionContainer"] p {{
        color: {t["text"]};
    }}
    div[data-testid="stMarkdownContainer"] p,
    div[data-testid="stMarkdownContainer"] li,
    div[data-testid="stCaptionContainer"] p,
    label[data-testid="stWidgetLabel"] p {{
        color: {t["text"]};
    }}
    /* Form inputs, selectboxes & popovers match active Light/Dark theme */
    div[data-baseweb="select"] > div,
    div[data-baseweb="input"] > div,
    div[data-baseweb="base-input"],
    div[data-baseweb="base-input"] input,
    div[data-baseweb="textarea"] textarea {{
        background-color: {t["card_bg"]} !important;
        color: {t["text"]} !important;
        border-color: {t["border_strong"]} !important;
    }}
    div[data-baseweb="select"] span,
    div[data-baseweb="select"] div {{
        color: {t["text"]} !important;
    }}
    ul[data-baseweb="menu"],
    div[data-baseweb="popover"] > div {{
        background-color: {t["card_bg"]} !important;
        color: {t["text"]} !important;
        border: 1px solid {t["border_strong"]} !important;
    }}
    ul[data-baseweb="menu"] li {{
        color: {t["text"]} !important;
    }}

    /* Metric cards */
    div[data-testid="stMetric"] {{
        background: {t["card_bg"]};
        border: 1px solid {t["border"]};
        border-radius: 14px;
        padding: 0.85rem 1rem;
        box-shadow: {t["shadow"]};
        transition: border-color 0.2s ease, transform 0.2s ease;
    }}
    div[data-testid="stMetric"]:hover {{
        border-color: {t["accent"]};
        transform: translateY(-1px);
    }}
    div[data-testid="stMetricLabel"] {{
        font-size: 0.78rem;
        font-weight: 600;
        color: {t["muted"]};
        text-transform: uppercase;
        letter-spacing: 0.04em;
    }}
    div[data-testid="stMetricValue"] {{
        font-family: 'JetBrains Mono', monospace;
        font-size: 1.55rem;
        font-weight: 700;
        color: {t["text"]};
    }}

    /* Sleek Pill Tabs */
    div[data-baseweb="tab-list"] {{
        gap: 5px;
        background: {t["card_bg"]};
        border: 1px solid {t["border"]};
        border-radius: 14px;
        padding: 5px;
        margin-bottom: 0.75rem;
        box-shadow: {t["shadow"]};
    }}
    button[data-baseweb="tab"] {{
        border-radius: 10px !important;
        padding: 0.38rem 0.56rem !important;
        font-weight: 600 !important;
        font-size: 0.80rem !important;
        color: {t["muted"]} !important;
        border: none !important;
        transition: all 0.18s ease !important;
    }}
    button[data-baseweb="tab"][aria-selected="true"] {{
        background: {t["accent_soft"]} !important;
        color: {t["accent_fg"]} !important;
        border: 1px solid {t["accent_border"]} !important;
        box-shadow: 0 2px 8px rgba(5, 150, 105, 0.14);
    }}
    div[data-baseweb="tab-highlight"] {{
        display: none !important;
    }}

    /* Buttons */
    div.stButton > button,
    div.stFormSubmitButton > button {{
        border-radius: 10px;
        border: 1px solid {t["border_strong"]} !important;
        background: {t["card_bg"]} !important;
        color: {t["text"]} !important;
        font-weight: 600;
        transition: all 0.18s ease;
    }}
    div.stButton > button p,
    div.stButton > button span,
    div.stFormSubmitButton > button p {{
        color: {t["text"]} !important;
    }}
    div.stButton > button:hover,
    div.stFormSubmitButton > button:hover {{
        border-color: {t["accent"]} !important;
        background: {t["accent_soft"]} !important;
        color: {t["accent_fg"]} !important;
    }}
    div.stButton > button:hover p {{
        color: {t["accent_fg"]} !important;
    }}
    div.stButton > button[kind="primary"],
    div.stFormSubmitButton > button[kind="primary"] {{
        background: linear-gradient(135deg, #059669, #10B981) !important;
        color: #FFFFFF !important;
        border: none !important;
    }}
    div.stButton > button[kind="primary"] p,
    div.stFormSubmitButton > button[kind="primary"] p {{
        color: #FFFFFF !important;
    }}
    div.stButton > button[kind="primary"]:hover {{
        background: linear-gradient(135deg, #047857, #059669) !important;
        color: #FFFFFF !important;
    }}
    div.stButton > button:disabled {{
        background: {t["accent_soft"]} !important;
        color: {t["accent_fg"]} !important;
        border: 1px solid {t["accent_border"]} !important;
        opacity: 1 !important;
    }}
    div.stButton > button:disabled p {{
        color: {t["accent_fg"]} !important;
    }}

    /* Welcome & Tournament Cards */
    .welcome-hero {{
        background: {t["welcome_bg"]};
        border: 1px solid {t["border_strong"]};
        border-radius: 20px;
        padding: 2rem 2.1rem;
        box-shadow: {t["hero_shadow"]};
        margin-bottom: 1rem;
    }}
    .welcome-pill {{
        display: inline-block;
        background: {t["done_bg"]};
        color: {t["done_fg"]};
        border: 1px solid {t["done_border"]};
        border-radius: 999px;
        padding: 4px 12px;
        font-size: 0.78rem;
        font-weight: 700;
        margin-bottom: 0.75rem;
    }}
    .feature-mini {{
        background: {t["feature_bg"]};
        border: 1px solid {t["border"]};
        border-radius: 12px;
        padding: 0.75rem 0.9rem;
        margin-bottom: 0.55rem;
    }}
    .tourn-card {{
        background: {t["card_bg"]};
        border: 1px solid {t["border_strong"]};
        border-radius: 18px;
        padding: 1.5rem 1.6rem;
        box-shadow: {t["hero_shadow"]};
        margin-bottom: 0.75rem;
    }}
    .tourn-ipl {{
        border-top: 5px solid #2563EB;
        background: {t["tourn_ipl_bg"]};
    }}
    .tourn-wc {{
        border-top: 5px solid #059669;
        background: {t["tourn_wc_bg"]};
    }}

    /* Brand Bar, Hero & Cards */
    .brand-bar {{
        display: flex;
        justify-content: space-between;
        align-items: center;
        flex-wrap: wrap;
        gap: 10px;
        margin-bottom: 0.75rem;
    }}
    .brand-title {{
        font-size: 1.5rem;
        font-weight: 800;
        letter-spacing: -0.02em;
        background: {t["brand_grad"]};
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }}
    .hero-card {{
        background: {t["hero_bg"]};
        border: 1px solid {t["border_strong"]};
        border-radius: 18px;
        padding: 1.25rem 1.5rem;
        margin-bottom: 0.65rem;
        box-shadow: {t["hero_shadow"]};
    }}
    @keyframes pulse-dot {{
        0%, 100% {{ opacity: 1; transform: scale(1); }}
        50% {{ opacity: 0.45; transform: scale(0.82); }}
    }}
    .live-dot {{
        display: inline-block;
        width: 8px;
        height: 8px;
        border-radius: 50%;
        background: #DC2626;
        margin-right: 6px;
        animation: pulse-dot 1.4s infinite ease-in-out;
    }}
    .live-pill {{
        display: inline-flex;
        align-items: center;
        background: {t["live_bg"]};
        color: {t["live_fg"]};
        border: 1px solid {t["live_border"]};
        border-radius: 999px;
        padding: 3px 11px;
        font-size: 0.74rem;
        font-weight: 700;
        letter-spacing: 0.06em;
    }}
    .done-pill {{
        display: inline-flex;
        align-items: center;
        background: {t["done_bg"]};
        color: {t["done_fg"]};
        border: 1px solid {t["done_border"]};
        border-radius: 999px;
        padding: 3px 11px;
        font-size: 0.74rem;
        font-weight: 700;
    }}
    .league-badge {{
        display: inline-block;
        background: {t["league_bg"]};
        color: {t["league_fg"]};
        border: 1px solid {t["league_border"]};
        border-radius: 999px;
        padding: 2px 9px;
        font-size: 0.72rem;
        font-weight: 700;
        margin-left: 6px;
    }}
    .team-badge {{
        display: inline-flex;
        align-items: center;
        justify-content: center;
        padding: 3px 10px;
        border-radius: 8px;
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.78rem;
        font-weight: 700;
        letter-spacing: 0.04em;
    }}
    .score-num {{
        font-family: 'JetBrains Mono', monospace;
        color: {t["accent"]};
        font-weight: 800;
    }}
    .wp-bar-wrap {{
        background: {t["wp_track"]};
        border: 1px solid {t["border_strong"]};
        border-radius: 999px;
        height: 11px;
        width: 100%;
        overflow: hidden;
        display: flex;
        margin-bottom: 0.85rem;
    }}
    .ball-pill {{
        display: inline-block;
        width: 29px;
        height: 29px;
        line-height: 29px;
        text-align: center;
        border-radius: 50%;
        font-family: 'JetBrains Mono', monospace;
        font-weight: 700;
        font-size: 0.78rem;
        margin-right: 4px;
        box-shadow: 0 2px 5px rgba(15, 23, 42, 0.14);
    }}
    .ball-w {{ background: linear-gradient(135deg, #EF4444, #DC2626); color: #FFFFFF; }}
    .ball-6 {{ background: linear-gradient(135deg, #10B981, #059669); color: #FFFFFF; }}
    .ball-4 {{ background: linear-gradient(135deg, #3B82F6, #2563EB); color: #FFFFFF; }}
    .ball-dot {{ background: {t["dot_bg"]}; color: {t["dot_fg"]}; }}
    .ball-run {{ background: {t["run_bg"]}; color: {t["run_fg"]}; border: 1px solid {t["border_strong"]}; }}
    .feed-card {{
        background: {t["card_bg"]};
        border: 1px solid {t["border"]};
        border-radius: 14px;
        padding: 1.05rem 1.25rem;
        margin-bottom: 0.75rem;
        box-shadow: {t["shadow"]};
        transition: border-color 0.2s ease;
    }}
    .feed-card:hover {{
        border-color: {t["accent"]};
    }}
    .ticker-card {{
        background: {t["card_bg"]};
        border: 1px solid {t["border"]};
        border-radius: 12px;
        padding: 0.6rem 0.85rem;
        margin-bottom: 0.35rem;
        box-shadow: {t["shadow"]};
    }}
    .ticker-active {{
        background: {t["accent_soft"]};
        border: 1px solid {t["accent"]};
        box-shadow: 0 4px 14px rgba(5, 150, 105, 0.16);
    }}
    .tag-chip {{
        display: inline-block;
        background: {t["accent_soft"]};
        color: {t["accent_fg"]};
        border: 1px solid {t["accent_border"]};
        border-radius: 999px;
        padding: 2px 9px;
        font-size: 0.73rem;
        margin-right: 6px;
        margin-top: 4px;
    }}
    .player-card {{
        background: {t["card_bg"]};
        border: 1px solid {t["border"]};
        border-radius: 16px;
        padding: 1.1rem 1.25rem;
        margin-bottom: 0.85rem;
        box-shadow: {t["shadow"]};
    }}
    </style>
    """


def render_cricketverse_html(base_url: str = "", google_verification: str = "") -> str:
    """Return the complete CRICKETVERSE React + Tailwind CSS single-page application."""
    canon = f'<link rel="canonical" href="{base_url}/" />' if base_url else ""
    gv_meta = f'<meta name="google-site-verification" content="{google_verification}" />' if google_verification else ""
    og_url = f'<meta property="og:url" content="{base_url}/" />' if base_url else ""
    seo_head = "\n".join(x for x in (canon, gv_meta, og_url) if x)
    html_doc = r"""<!DOCTYPE html>
<html lang="en" class="dark">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>CRICKETVERSE — Live Cricket Scores, Ball-by-Ball Commentary, IPL &amp; World Cup</title>
  <meta name="description" content="CRICKETVERSE is a live cricket platform featuring real-time ball-by-ball scoreboards, live video streams, official JioHotstar &amp; ICC.tv links, World Cup &amp; IPL standings, match highlights, news, and player stats." />
  <meta name="keywords" content="CRICKETVERSE, live cricket score, ball by ball cricket commentary, IPL live, World Cup live, cricket highlights, JioHotstar cricket, cricket news, cricket stats" />
  <meta name="robots" content="index, follow" />
  <meta property="og:type" content="website" />
  <meta property="og:title" content="CRICKETVERSE — Ultimate Live Cricket Platform" />
  <meta property="og:description" content="Live cricket scores, real-time ball-by-ball commentary, live TV streams, IPL &amp; World Cup hubs, match highlights, and player stats." />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="CRICKETVERSE — Ultimate Live Cricket Platform" />
  <meta name="twitter:description" content="Follow every ball live, watch cricket highlights, check IPL &amp; World Cup standings, and explore player profiles." />
  __SEO_HEAD__
  <script type="application/ld+json">
  {
    "@context": "https://schema.org",
    "@type": "WebSite",
    "name": "CRICKETVERSE",
    "description": "Live cricket scores, ball-by-ball commentary, live video streaming, World Cup & IPL coverage, match highlights, news, and player statistics."
  }
  </script>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&family=JetBrains+Mono:wght@500;700&display=swap" rel="stylesheet" />
  <script src="https://cdn.tailwindcss.com"></script>
  <script>
    tailwind.config = {
      darkMode: 'class',
      theme: {
        extend: {
          fontFamily: {
            sans: ['Inter', 'system-ui', 'sans-serif'],
            mono: ['JetBrains Mono', 'monospace'],
          },
        },
      },
    };
  </script>
  <script crossorigin src="https://unpkg.com/react@18/umd/react.production.min.js"></script>
  <script crossorigin src="https://unpkg.com/react-dom@18/umd/react-dom.production.min.js"></script>
  <script src="https://unpkg.com/@babel/standalone/babel.min.js"></script>
  <script src="https://cdn.jsdelivr.net/npm/hls.js@latest"></script>
  <style>
    body { font-family: 'Inter', system-ui, sans-serif; }
    .mono { font-family: 'JetBrains Mono', monospace; }
    @keyframes pulseDot {
      0%, 100% { transform: scale(1); opacity: 1; }
      50% { transform: scale(1.45); opacity: 0.45; }
    }
    .live-dot { animation: pulseDot 1.3s ease-in-out infinite; }
    ::-webkit-scrollbar { width: 6px; height: 6px; }
    ::-webkit-scrollbar-thumb { background: rgba(148,163,184,0.3); border-radius: 999px; }
  </style>
</head>
<body class="bg-[#060B17] text-slate-100 antialiased">
  <div id="root">
    <div style="min-height:100vh;display:flex;align-items:center;justify-content:center;background:#060B17;color:#34D399;font-weight:700;font-size:1.1rem;">
      Loading CRICKETVERSE Live Broadcast Engine...
    </div>
  </div>

  <script type="text/babel">
    const { useState, useEffect, useRef, useMemo } = React;

    const NAV_ITEMS = [
      { id: 'HOME', label: 'HOME' },
      { id: 'LIVE', label: 'LIVE' },
      { id: 'IPL', label: 'IPL' },
      { id: 'WORLD_CUP', label: 'WORLD CUP' },
      { id: 'MATCHES', label: 'MATCHES' },
      { id: 'VIDEOS', label: 'VIDEOS' },
      { id: 'NEWS', label: 'NEWS' },
      { id: 'PLAYERS', label: 'PLAYERS' },
    ];

    const TEAM_LOGO_URLS = {
      // Official IPL Franchise Logos (documents.iplt20.com — verified 200 image/png)
      CSK:  'https://documents.iplt20.com/ipl/CSK/logos/Logooutline/CSKoutline.png',
      MI:   'https://documents.iplt20.com/ipl/MI/Logos/Logooutline/MIoutline.png',
      RCB:  'https://documents.iplt20.com/ipl/RCB/Logos/Logooutline/RCBoutline.png',
      KKR:  'https://documents.iplt20.com/ipl/KKR/Logos/Logooutline/KKRoutline.png',
      SRH:  'https://documents.iplt20.com/ipl/SRH/Logos/Logooutline/SRHoutline.png',
      RR:   'https://documents.iplt20.com/ipl/RR/Logos/Logooutline/RRoutline.png',
      DC:   'https://documents.iplt20.com/ipl/DC/Logos/LogoOutline/DCoutline.png',
      PBKS: 'https://documents.iplt20.com/ipl/PBKS/Logos/Logooutline/PBKSoutline.png',
      GT:   'https://documents.iplt20.com/ipl/GT/Logos/Logooutline/GToutline.png',
      LSG:  'https://documents.iplt20.com/ipl/LSG/Logos/Logooutline/LSGoutline.png',
      // National Team Official Flags (flagcdn.com — verified 200 image/png)
      IND:  'https://flagcdn.com/w160/in.png',
      AUS:  'https://flagcdn.com/w160/au.png',
      ENG:  'https://flagcdn.com/w160/gb-eng.png',
      SA:   'https://flagcdn.com/w160/za.png',
      NZ:   'https://flagcdn.com/w160/nz.png',
      PAK:  'https://flagcdn.com/w160/pk.png',
      CAN:  'https://flagcdn.com/w160/ca.png',
      UGA:  'https://flagcdn.com/w160/ug.png',
      SL:   'https://flagcdn.com/w160/lk.png',
      BAN:  'https://flagcdn.com/w160/bd.png',
      AFG:  'https://flagcdn.com/w160/af.png',
      IRE:  'https://flagcdn.com/w160/ie.png',
      ZIM:  'https://flagcdn.com/w160/zw.png',
      NED:  'https://flagcdn.com/w160/nl.png',
      SCO:  'https://flagcdn.com/w160/gb-sct.png',
      USA:  'https://flagcdn.com/w160/us.png',
      WI:   'https://flagcdn.com/w160/jm.png',
      PHI:  'https://flagcdn.com/w160/ph.png',
      SIN:  'https://flagcdn.com/w160/sg.png',
      THA:  'https://flagcdn.com/w160/th.png',
      BHR:  'https://flagcdn.com/w160/bh.png',
      BHU:  'https://flagcdn.com/w160/bt.png',
      MDV:  'https://flagcdn.com/w160/mv.png',
    };

    const TEAM_BRAND_META = {
      // IPL Franchises
      CSK: { p: '#F9CD05', s: '#1C3C8C', emblem: 'crown' },
      MI:  { p: '#004BA0', s: '#D1AB3E', emblem: 'chakra' },
      RCB: { p: '#EC1C24', s: '#D4AF37', emblem: 'shield_star' },
      KKR: { p: '#6D28D9', s: '#F59E0B', emblem: 'helmet' },
      SRH: { p: '#F26522', s: '#111827', emblem: 'sun' },
      RR:  { p: '#EA1A85', s: '#254AA5', emblem: 'crown' },
      DC:  { p: '#0070F3', s: '#EF1B23', emblem: 'bolt' },
      PBKS:{ p: '#ED1B24', s: '#E2E8F0', emblem: 'shield_star' },
      GT:  { p: '#38BDF8', s: '#D4AF37', emblem: 'bolt' },
      LSG: { p: '#0057E7', s: '#F97316', emblem: 'wings' },
      // International & World Cup Teams
      IND: { p: '#0078FF', s: '#FF9933', emblem: 'chakra' },
      AUS: { p: '#FFD100', s: '#00843D', emblem: 'stars' },
      ENG: { p: '#CF142B', s: '#00247D', emblem: 'crown' },
      SA:  { p: '#007A4D', s: '#FFB81C', emblem: 'diamond' },
      NZ:  { p: '#E5E7EB', s: '#0F172A', emblem: 'fern' },
      PAK: { p: '#01411C', s: '#22C55E', emblem: 'crescent' },
      CAN: { p: '#D80621', s: '#FFFFFF', emblem: 'leaf' },
      UGA: { p: '#FACC15', s: '#111827', emblem: 'sun' },
      SL:  { p: '#003580', s: '#FFBE29', emblem: 'shield_star' },
      WI:  { p: '#7B0041', s: '#F59E0B', emblem: 'stumps' },
      BAN: { p: '#006A4E', s: '#F42A41', emblem: 'sun' },
      AFG: { p: '#0284C7', s: '#EF4444', emblem: 'stars' },
      IRE: { p: '#16A34A', s: '#F8FAFC', emblem: 'leaf' },
      ZIM: { p: '#DC2626', s: '#FACC15', emblem: 'stumps' },
      NED: { p: '#F97316', s: '#1E3A8A', emblem: 'crown' },
      SCO: { p: '#1D4ED8', s: '#E2E8F0', emblem: 'diamond' },
      USA: { p: '#2563EB', s: '#EF4444', emblem: 'stars' },
    };

    function TeamCrest({ code, logoUrl, color, secondary, size = 34 }) {
      const [imgErr, setImgErr] = useState(false);
      const cUpper = String(code || 'TM').toUpperCase().slice(0, 4);
      const runtimeLogos = (typeof window !== 'undefined' && window.__CV_TEAM_LOGOS__) || {};
      const resolvedUrl = logoUrl || runtimeLogos[cUpper] || TEAM_LOGO_URLS[cUpper] || '';
      const brand = TEAM_BRAND_META[cUpper] || {};
      const pCol = color || brand.p || '#10B981';
      const sCol = secondary || brand.s || '#0F172A';
      const emblem = brand.emblem || 'stumps';
      const gradId = `cv_g_${cUpper}_${size}`;

      useEffect(() => { setImgErr(false); }, [resolvedUrl]);

      if (resolvedUrl && !imgErr) {
        const isFlag = resolvedUrl.includes('flagcdn.com');
        return (
          <div
            style={{
              width: size,
              height: size,
              borderColor: `${pCol}66`,
              background: isFlag ? 'transparent' : 'rgba(255,255,255,0.08)',
            }}
            className="rounded-full border overflow-hidden flex items-center justify-center shrink-0 select-none shadow-sm"
          >
            <img
              src={resolvedUrl}
              alt={`${cUpper} logo`}
              onError={() => setImgErr(true)}
              className={isFlag ? 'w-full h-full object-cover' : 'w-[86%] h-[86%] object-contain'}
              loading="lazy"
            />
          </div>
        );
      }

      const renderEmblem = () => {
        if (emblem === 'crown') {
          return <path d="M14 23 L17 15 L24 20 L31 15 L34 23 Z M14 25 H34" fill={sCol} stroke="#FFFFFF" strokeWidth="1.2" strokeLinejoin="round" />;
        }
        if (emblem === 'chakra') {
          return (
            <g stroke="#FFFFFF" strokeWidth="1.4" fill="none">
              <circle cx="24" cy="18.5" r="6" fill={`${sCol}44`} />
              <circle cx="24" cy="18.5" r="1.5" fill="#FFFFFF" />
              <line x1="24" y1="12.5" x2="24" y2="24.5" />
              <line x1="18" y1="18.5" x2="30" y2="18.5" />
              <line x1="19.8" y1="14.3" x2="28.2" y2="22.7" />
              <line x1="28.2" y1="14.3" x2="19.8" y2="22.7" />
            </g>
          );
        }
        if (emblem === 'sun') {
          return (
            <g fill={sCol} stroke="#FFFFFF" strokeWidth="1.1">
              <circle cx="24" cy="19" r="4.5" />
              <path d="M24 11 V13 M24 25 V27 M16 19 H18 M30 19 H32 M18.5 13.5 L20 15 M28 23 L29.5 24.5 M29.5 13.5 L28 15 M20 23 L18.5 24.5" stroke="#FFFFFF" strokeLinecap="round" />
            </g>
          );
        }
        if (emblem === 'bolt') {
          return <path d="M26 11 L19 20 H24 L22 27 L29 18 H24 Z" fill={sCol} stroke="#FFFFFF" strokeWidth="1.1" strokeLinejoin="round" />;
        }
        if (emblem === 'helmet') {
          return <path d="M17 23 C17 15 21 12 25 12 C30 12 32 16 32 21 L27 21 L27 24 L17 24 Z" fill={sCol} stroke="#FFFFFF" strokeWidth="1.1" />;
        }
        if (emblem === 'crescent') {
          return (
            <g fill="#FFFFFF">
              <path d="M26 13 A6.5 6.5 0 1 0 26 24 A5 5 0 1 1 26 13 Z" />
              <circle cx="27.5" cy="18.5" r="1.7" fill={sCol} />
            </g>
          );
        }
        if (emblem === 'leaf') {
          return <path d="M24 11 L26.5 16 L31 15 L28 19 L31 22 L25.5 22 L25.5 25.5 H22.5 V22 L17 22 L20 19 L17 15 L21.5 16 Z" fill="#FFFFFF" />;
        }
        if (emblem === 'fern') {
          return <path d="M17 24 C20 17 25 13 31 12 C27 16 24 20 22 25 M21 18 L27 18 M23 15 L29 15" stroke="#FFFFFF" strokeWidth="1.6" fill="none" strokeLinecap="round" />;
        }
        if (emblem === 'wings') {
          return <path d="M13 17 L21 20 L24 13 L27 20 L35 17 L29 24 H19 Z" fill={sCol} stroke="#FFFFFF" strokeWidth="1.1" strokeLinejoin="round" />;
        }
        if (emblem === 'diamond') {
          return <path d="M24 11 L31 18.5 L24 26 L17 18.5 Z" fill={sCol} stroke="#FFFFFF" strokeWidth="1.2" />;
        }
        if (emblem === 'stars' || emblem === 'shield_star') {
          return <path d="M24 11.5 L26.2 16.2 L31.2 16.8 L27.5 20.3 L28.4 25.3 L24 22.8 L19.6 25.3 L20.5 20.3 L16.8 16.8 L21.8 16.2 Z" fill={sCol} stroke="#FFFFFF" strokeWidth="1.1" strokeLinejoin="round" />;
        }
        return (
          <g stroke="#FFFFFF" strokeWidth="1.5" strokeLinecap="round">
            <line x1="20" y1="14" x2="20" y2="24" />
            <line x1="24" y1="13" x2="24" y2="24" />
            <line x1="28" y1="14" x2="28" y2="24" />
            <line x1="19" y1="13.5" x2="29" y2="13.5" stroke={sCol} strokeWidth="1.8" />
          </g>
        );
      };

      return (
        <svg
          width={size}
          height={size}
          viewBox="0 0 48 48"
          className="shrink-0 select-none drop-shadow"
          aria-label={`${cUpper} logo`}
        >
          <defs>
            <linearGradient id={gradId} x1="0%" y1="0%" x2="100%" y2="100%">
              <stop offset="0%" stopColor={pCol} />
              <stop offset="100%" stopColor={sCol} />
            </linearGradient>
          </defs>
          <path
            d="M24 3 L42 9 V23 C42 34 34 41.5 24 45 C14 41.5 6 34 6 23 V9 Z"
            fill={`url(#${gradId})`}
            stroke="rgba(255,255,255,0.6)"
            strokeWidth="2"
          />
          <path
            d="M24 5.5 L39.5 10.6 V22.8 C39.5 32.3 32.6 38.8 24 42 C15.4 38.8 8.5 32.3 8.5 22.8 V10.6 Z"
            fill="rgba(6,11,23,0.42)"
          />
          {renderEmblem()}
          <rect x="11" y="27.5" width="26" height="10" rx="4" fill="rgba(6,11,23,0.84)" stroke="rgba(255,255,255,0.35)" strokeWidth="0.9" />
          <text
            x="24"
            y="34.8"
            textAnchor="middle"
            fill="#FFFFFF"
            fontSize={cUpper.length >= 4 ? '6.6' : '7.5'}
            fontWeight="900"
            fontFamily="Inter, system-ui, sans-serif"
            letterSpacing="0.4"
          >
            {cUpper}
          </text>
        </svg>
      );
    }

    function LivePill({ text = 'LIVE', pulse = true }) {
      return (
        <span className="inline-flex items-center gap-1.5 px-2.5 py-0.5 rounded-full text-[11px] font-extrabold uppercase tracking-wider bg-red-500/15 text-red-400 border border-red-500/40">
          {pulse && <span className="w-2 h-2 rounded-full bg-red-500 live-dot"></span>}
          {text}
        </span>
      );
    }

    function BallBadge({ token, large = false }) {
      const t = String(token || '•');
      let cls = 'bg-slate-800 text-slate-300 border-slate-700';
      if (t === 'W') cls = 'bg-red-500/20 text-red-400 border-red-500/50';
      else if (t === '6') cls = 'bg-emerald-500/20 text-emerald-400 border-emerald-500/50';
      else if (t === '4') cls = 'bg-sky-500/20 text-sky-400 border-sky-500/50';
      else if (t.includes('wd') || t.includes('nb')) cls = 'bg-amber-500/20 text-amber-300 border-amber-500/50';
      else if (t !== '•' && t !== '0') cls = 'bg-slate-700/70 text-white border-slate-600';
      const sz = large ? 'w-8 h-8 text-xs' : 'w-7 h-7 text-[11px]';
      return (
        <span className={`${sz} ${cls} inline-flex items-center justify-center rounded-full border font-mono font-bold shrink-0`}>
          {t}
        </span>
      );
    }

    function getYoutubeEmbed(url, quality = 'auto') {
      const m = String(url || '').match(/(?:v=|\/embed\/|\/live\/|\/shorts\/|youtu\.be\/)([A-Za-z0-9_-]{11})/);
      if (!m) return null;
      const vq = quality === '1080p' ? '&vq=hd1080' : (quality === '720p' ? '&vq=hd720' : '');
      return `https://www.youtube.com/embed/${m[1]}?rel=0&modestbranding=1${vq}`;
    }

    function VideoPlayer({ url, title, broadcasters = [], onCustomPlay, isDark }) {
      const videoRef = useRef(null);
      const [quality, setQuality] = useState('auto');
      const [customInput, setCustomInput] = useState('');
      const [volume, setVolume] = useState(0.85);
      const [isPlaying, setIsPlaying] = useState(true);
      const isHls = String(url || '').toLowerCase().split('?')[0].endsWith('.m3u8');
      const isMp4 = String(url || '').toLowerCase().split('?')[0].endsWith('.mp4');
      const ytEmbed = getYoutubeEmbed(url, quality);

      useEffect(() => {
        if (!isHls || !videoRef.current || !window.Hls) return;
        const video = videoRef.current;
        if (window.Hls.isSupported()) {
          const hls = new window.Hls();
          hls.loadSource(url);
          hls.attachMedia(video);
          return () => hls.destroy();
        } else if (video.canPlayType('application/vnd.apple.mpegurl')) {
          video.src = url;
        }
      }, [url, isHls]);

      const togglePlay = () => {
        if (!videoRef.current) return;
        if (videoRef.current.paused) {
          videoRef.current.play();
          setIsPlaying(true);
        } else {
          videoRef.current.pause();
          setIsPlaying(false);
        }
      };

      const togglePiP = async () => {
        try {
          if (videoRef.current && document.pictureInPictureEnabled) {
            if (document.pictureInPictureElement) await document.exitPictureInPicture();
            else await videoRef.current.requestPictureInPicture();
          }
        } catch (e) {}
      };

      const goFullscreen = () => {
        const el = videoRef.current || document.getElementById('cv-player-frame');
        if (el && el.requestFullscreen) el.requestFullscreen();
      };

      const cardCls = isDark ? 'bg-[#0B1220] border-slate-800' : 'bg-white border-slate-200';
      const inputCls = isDark ? 'bg-slate-900 border-slate-700 text-white placeholder-slate-400' : 'bg-slate-50 border-slate-300 text-slate-900';

      return (
        <div className={`rounded-2xl border p-3.5 shadow-lg ${cardCls}`}>
          <div className="flex flex-wrap items-center justify-between gap-2 mb-2.5">
            <div className="flex items-center gap-2 min-w-0">
              <LivePill text={String(title || '').toUpperCase().includes('LIVE') ? 'LIVE STREAM' : 'VIDEO'} />
              <span className="text-xs sm:text-sm font-semibold truncate">{title || 'Official Match Video & Live Stream'}</span>
            </div>
            <div className="flex items-center gap-1.5">
              <select
                value={quality}
                onChange={(e) => setQuality(e.target.value)}
                className={`text-xs rounded-lg border px-2 py-1 ${inputCls}`}
                title="Video Quality"
              >
                <option value="auto">Auto Quality</option>
                <option value="1080p">1080p HD</option>
                <option value="720p">720p HD</option>
              </select>
              <button
                onClick={goFullscreen}
                className="text-xs px-2.5 py-1 rounded-lg bg-slate-800 hover:bg-slate-700 text-slate-200 border border-slate-700"
                title="Fullscreen"
              >
                ⛶ Full
              </button>
            </div>
          </div>

          <div className="relative w-full aspect-video rounded-xl overflow-hidden bg-black border border-slate-800">
            {ytEmbed ? (
              <iframe
                id="cv-player-frame"
                src={ytEmbed}
                className="w-full h-full"
                allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share"
                allowFullScreen
                title={title || 'CRICKETVERSE Player'}
              ></iframe>
            ) : (isHls || isMp4) ? (
              <video
                ref={videoRef}
                src={isMp4 ? url : undefined}
                controls
                autoPlay
                playsInline
                className="w-full h-full"
              />
            ) : (
              <div className="w-full h-full flex flex-col items-center justify-center p-6 text-center bg-gradient-to-br from-[#0B1426] to-[#060B17]">
                <div className="text-emerald-400 font-extrabold text-sm uppercase tracking-widest mb-2">Official Match Centre</div>
                <p className="text-slate-300 text-sm max-w-md mb-4">
                  Authorized live broadcast streams for this fixture are hosted on official rights-holder portals.
                </p>
                <div className="flex flex-wrap justify-center gap-2">
                  {broadcasters.slice(0, 3).map((b) => (
                    <a
                      key={b.name}
                      href={b.url}
                      target="_blank"
                      rel="noreferrer"
                      className="px-3.5 py-2 rounded-xl bg-emerald-500 hover:bg-emerald-400 text-slate-950 font-bold text-xs transition"
                    >
                      Watch on {b.name.split(' ')[0]} ↗
                    </a>
                  ))}
                </div>
              </div>
            )}
          </div>

          {(isHls || isMp4) && (
            <div className="flex flex-wrap items-center gap-3 mt-2.5 text-xs">
              <button onClick={togglePlay} className="px-2.5 py-1 rounded-lg bg-emerald-500/20 text-emerald-400 border border-emerald-500/40 font-semibold">
                {isPlaying ? '⏸ Pause' : '▶ Play'}
              </button>
              <label className="flex items-center gap-1.5 text-slate-400">
                🔊
                <input
                  type="range"
                  min="0"
                  max="1"
                  step="0.05"
                  value={volume}
                  onChange={(e) => {
                    const v = parseFloat(e.target.value);
                    setVolume(v);
                    if (videoRef.current) videoRef.current.volume = v;
                  }}
                />
              </label>
              <button onClick={togglePiP} className="px-2.5 py-1 rounded-lg bg-slate-800 text-slate-200 border border-slate-700">
                ⧉ PiP
              </button>
            </div>
          )}

          <div className="mt-3 flex flex-col sm:flex-row gap-2">
            <input
              type="text"
              value={customInput}
              onChange={(e) => setCustomInput(e.target.value)}
              placeholder="Paste authorized YouTube Live, .m3u8, or .mp4 stream URL..."
              className={`flex-1 rounded-xl border px-3 py-1.5 text-xs outline-none focus:border-emerald-500 ${inputCls}`}
            />
            <button
              onClick={() => {
                if (customInput.trim()) {
                  onCustomPlay(customInput.trim());
                  setCustomInput('');
                }
              }}
              className="px-3.5 py-1.5 rounded-xl bg-emerald-500 hover:bg-emerald-400 text-slate-950 font-bold text-xs transition shrink-0"
            >
              ▶ Load Stream
            </button>
          </div>
        </div>
      );
    }

    function MatchScoreCard({ m, isActive, onClick, isSaved, onToggleSave, isDark }) {
      const baseCls = isDark
        ? (isActive ? 'bg-slate-900/95 border-emerald-500/80 ring-1 ring-emerald-500/40' : 'bg-[#0B1220] border-slate-800 hover:border-slate-700')
        : (isActive ? 'bg-emerald-50/70 border-emerald-500 ring-1 ring-emerald-400' : 'bg-white border-slate-200 hover:border-slate-300');
      return (
        <div
          onClick={onClick}
          className={`rounded-2xl border p-3.5 cursor-pointer transition shadow-sm ${baseCls}`}
        >
          <div className="flex items-center justify-between gap-2 mb-2">
            <div className="flex items-center gap-1.5 min-w-0">
              {m.status === 'LIVE' ? (
                <LivePill text="LIVE" />
              ) : m.status === 'UPCOMING' ? (
                <span className="px-2 py-0.5 rounded-full text-[10px] font-bold bg-amber-500/15 text-amber-400 border border-amber-500/30">UPCOMING</span>
              ) : (
                <span className="px-2 py-0.5 rounded-full text-[10px] font-bold bg-emerald-500/15 text-emerald-400 border border-emerald-500/30">FINAL</span>
              )}
              <span className="text-[10px] font-bold px-2 py-0.5 rounded-md bg-slate-800/80 text-slate-300 truncate">{m.league} • {m.match_format}</span>
            </div>
            <button
              onClick={(e) => { e.stopPropagation(); onToggleSave(m.match_id); }}
              className={`text-xs px-1.5 py-0.5 rounded ${isSaved ? 'text-amber-400' : 'text-slate-500 hover:text-slate-300'}`}
              title={isSaved ? 'Saved match' : 'Save match'}
            >
              {isSaved ? '★' : '☆'}
            </button>
          </div>
          <div className="text-xs font-semibold text-slate-400 truncate mb-2">{m.title}</div>
          <div className="space-y-1.5">
            <div className="flex items-center justify-between">
              <div className="flex items-center gap-2">
                <TeamCrest code={m.team_a} color={m.team_a_color} secondary={m.team_a_secondary} size={28} />
                <span className="font-bold text-sm">{m.team_a_name}</span>
              </div>
              <span className="mono font-extrabold text-sm text-emerald-400">
                {m.batting_team === m.team_a
                  ? `${m.runs}/${m.wickets} (${m.overs_str})`
                  : (m.first_innings_team === m.team_a && m.first_innings_score !== null ? `${m.first_innings_score}/${m.first_innings_wickets}` : '—')}
              </span>
            </div>
            <div className="flex items-center justify-between">
              <div className="flex items-center gap-2">
                <TeamCrest code={m.team_b} color={m.team_b_color} secondary={m.team_b_secondary} size={28} />
                <span className="font-bold text-sm">{m.team_b_name}</span>
              </div>
              <span className="mono font-extrabold text-sm text-emerald-400">
                {m.batting_team === m.team_b
                  ? `${m.runs}/${m.wickets} (${m.overs_str})`
                  : (m.first_innings_team === m.team_b && m.first_innings_score !== null ? `${m.first_innings_score}/${m.first_innings_wickets}` : '—')}
              </span>
            </div>
          </div>
          <div className="mt-2.5 pt-2 border-t border-slate-800/60 flex items-center justify-between text-[11px] text-slate-400">
            <span className="truncate">{m.chase_note || m.venue_name}</span>
            <span className="text-[10px] font-mono opacity-75 shrink-0 ml-2">{m.source === 'SIMULATOR' ? 'SIMULATED' : 'LIVE API'}</span>
          </div>
        </div>
      );
    }

    function App() {
      const [data, setData] = useState(null);
      const [loading, setLoading] = useState(true);
      const [nav, setNav] = useState('HOME');
      const [activeMatchId, setActiveMatchId] = useState(null);
      const [wsConnected, setWsConnected] = useState(false);
      const [autoLive, setAutoLive] = useState(true);
      const [liveStreams, setLiveStreams] = useState([]);
      const [playerUrl, setPlayerUrl] = useState('');
      const [playerTitle, setPlayerTitle] = useState('');
      const [customStreamLock, setCustomStreamLock] = useState(false);
      const [scoreTab, setScoreTab] = useState('BALLS');
      const [searchQuery, setSearchQuery] = useState('');
      const [searchResults, setSearchResults] = useState(null);

      // Section filters
      const [wcTab, setWcTab] = useState('qualifier_playoff');
      const [iplTab, setIplTab] = useState('POINTS');
      const [selectedIplTeam, setSelectedIplTeam] = useState('CSK');
      const [matchStatusFilter, setMatchStatusFilter] = useState('ALL');
      const [matchLeagueFilter, setMatchLeagueFilter] = useState('ALL');
      const [videoCategory, setVideoCategory] = useState('All');
      const [videoSearch, setVideoSearch] = useState('');
      const [videos, setVideos] = useState([]);
      const [newsCategory, setNewsCategory] = useState('All');
      const [newsItems, setNewsItems] = useState([]);
      const [selectedPlayerId, setSelectedPlayerId] = useState('ind_sky');
      const [comparePlayerId, setComparePlayerId] = useState('ipl_kohli');
      const [playerSearch, setPlayerSearch] = useState('');

      // Auth, Theme & Notifications
      const [user, setUser] = useState(null);
      const [prefs, setPrefs] = useState({
        fav_teams: ['IND', 'CSK'],
        fav_players: ['Virat Kohli', 'Jasprit Bumrah'],
        saved_matches: [],
        reminders: [],
        theme: 'Dark',
        notify_wickets: true,
        notify_innings: true,
        notify_results: true,
      });
      const [authOpen, setAuthOpen] = useState(false);
      const [authMode, setAuthMode] = useState('LOGIN');
      const [authName, setAuthName] = useState('');
      const [authEmail, setAuthEmail] = useState('');
      const [authPw, setAuthPw] = useState('');
      const [authPwConfirm, setAuthPwConfirm] = useState('');
      const [authMsg, setAuthMsg] = useState('');
      const [ownerInboxOpen, setOwnerInboxOpen] = useState(false);
      const [ownerSignups, setOwnerSignups] = useState([]);
      const [ownerUnread, setOwnerUnread] = useState(0);
      const [toasts, setToasts] = useState([]);

      const isDark = prefs.theme !== 'Light';

      useEffect(() => {
        document.documentElement.classList.toggle('dark', isDark);
        document.body.className = isDark ? 'bg-[#060B17] text-slate-100 antialiased' : 'bg-slate-50 text-slate-900 antialiased';
      }, [isDark]);

      const pushToast = (text, kind = 'info') => {
        const id = Date.now() + Math.random();
        setToasts((prev) => [{ id, text, kind }, ...prev].slice(0, 4));
        setTimeout(() => {
          setToasts((prev) => prev.filter((t) => t.id !== id));
        }, 5500);
      };

      const fetchBootstrap = async () => {
        try {
          const res = await fetch('/api/bootstrap');
          const json = await res.json();
          if (json.team_logos) window.__CV_TEAM_LOGOS__ = json.team_logos;
          setData(json);
          if (json.user) {
            setUser(json.user);
            if (json.user.is_owner) loadOwnerSignups();
          }
          if (json.preferences) setPrefs(json.preferences);
          setVideos(json.videos || []);
          setNewsItems(json.news || []);
          const firstId = json.default_match_id || Object.keys(json.matches || {})[0];
          setActiveMatchId((cur) => cur || firstId);
        } catch (err) {
          console.error(err);
        } finally {
          setLoading(false);
        }
      };

      useEffect(() => {
        fetchBootstrap();
      }, []);

      // Real-time WebSocket connection for automatic ball-by-ball score updates
      useEffect(() => {
        const proto = window.location.protocol === 'https:' ? 'wss:' : 'ws:';
        let ws;
        let closed = false;

        const connect = () => {
          ws = new WebSocket(`${proto}//${window.location.host}/ws/live`);
          ws.onopen = () => setWsConnected(true);
          ws.onclose = () => {
            setWsConnected(false);
            if (!closed) setTimeout(connect, 2500);
          };
          ws.onmessage = (evt) => {
            try {
              const msg = JSON.parse(evt.data);
              if (msg.type === 'owner_signup' && msg.message) {
                pushToast(msg.message, 'info');
                setOwnerUnread((n) => n + 1);
                if (msg.signup) setOwnerSignups((prev) => [msg.signup, ...prev]);
              } else if (msg.type === 'tick' && msg.matches) {
                setData((prev) => (prev ? { ...prev, matches: msg.matches } : prev));
                if (Array.isArray(msg.alerts) && msg.alerts.length > 0) {
                  msg.alerts.forEach((al) => {
                    if (al.kind === 'WICKET' && prefs.notify_wickets) pushToast(`🔴 ${al.text}`, 'wicket');
                    else if (al.kind === 'RESULT' && prefs.notify_results) pushToast(`🏆 ${al.text}`, 'result');
                    else if (al.kind === 'INNINGS' && prefs.notify_innings) pushToast(`⚡ ${al.text}`, 'info');
                  });
                }
              }
            } catch (e) {}
          };
        };
        connect();
        return () => {
          closed = true;
          if (ws) ws.close();
        };
      }, [user?.email, prefs.notify_wickets, prefs.notify_innings, prefs.notify_results]);

      const activeMatch = useMemo(() => {
        if (!data || !data.matches) return null;
        return data.matches[activeMatchId] || Object.values(data.matches)[0] || null;
      }, [data, activeMatchId]);

      const loadStreamsForMatch = async (match) => {
        if (!match) return;
        try {
          const q = `${match.team_a_name} vs ${match.team_b_name} ${match.title} live cricket`;
          const res = await fetch(`/api/live-streams?q=${encodeURIComponent(q)}&league=${encodeURIComponent(match.league)}&teams=${encodeURIComponent(match.team_a_name + ',' + match.team_b_name)}`);
          const json = await res.json();
          const streams = json.streams || [];
          setLiveStreams(streams);
          if (!customStreamLock) {
            if (streams.length > 0) {
              setPlayerUrl(streams[0].url);
              setPlayerTitle(`🔴 LIVE: ${streams[0].title} — ${streams[0].channel_name}`);
            } else if (json.fallback_video) {
              setPlayerUrl(json.fallback_video.url);
              setPlayerTitle(`${json.fallback_video.title} — ${json.fallback_video.channel_name}`);
            }
          }
        } catch (e) {}
      };

      useEffect(() => {
        if (activeMatch) {
          setCustomStreamLock(false);
          loadStreamsForMatch(activeMatch);
        }
      }, [activeMatch?.match_id]);

      const savePrefs = async (nextPrefs) => {
        setPrefs(nextPrefs);
        try {
          await fetch('/api/preferences', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(nextPrefs),
          });
        } catch (e) {}
      };

      const toggleArrayPref = (field, value) => {
        const cur = Array.isArray(prefs[field]) ? prefs[field] : [];
        const next = cur.includes(value) ? cur.filter((x) => x !== value) : [...cur, value];
        savePrefs({ ...prefs, [field]: next });
      };

      const matchControl = async (action) => {
        if (!activeMatch) return;
        const res = await fetch(`/api/matches/${encodeURIComponent(activeMatch.match_id)}/control`, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ action }),
        });
        const json = await res.json();
        if (action === 'toggle_auto' && typeof json.auto_live === 'boolean') setAutoLive(json.auto_live);
        if (json.matches) setData((prev) => ({ ...prev, matches: json.matches }));
      };

      const refreshVideos = async (cat = videoCategory, q = videoSearch) => {
        const res = await fetch(`/api/videos?category=${encodeURIComponent(cat)}&q=${encodeURIComponent(q)}`);
        const json = await res.json();
        setVideos(json.videos || []);
      };

      const refreshNews = async (cat = newsCategory) => {
        const res = await fetch(`/api/news?category=${encodeURIComponent(cat)}`);
        const json = await res.json();
        setNewsItems(json.news || []);
      };

      const runGlobalSearch = async (q) => {
        setSearchQuery(q);
        if (!q.trim()) { setSearchResults(null); return; }
        const res = await fetch(`/api/search?q=${encodeURIComponent(q.trim())}`);
        const json = await res.json();
        setSearchResults(json);
      };

      const loadOwnerSignups = async () => {
        try {
          const res = await fetch('/api/owner/signups');
          if (res.ok) {
            const json = await res.json();
            if (json.ok && Array.isArray(json.signups)) setOwnerSignups(json.signups);
          }
        } catch (e) {}
      };

      const submitAuth = async (e) => {
        e.preventDefault();
        setAuthMsg('');
        if (authMode === 'SIGNUP' && authPw !== authPwConfirm) {
          setAuthMsg('Passwords do not match.');
          return;
        }
        const endpoint = authMode === 'LOGIN' ? '/api/auth/login' : '/api/auth/signup';
        const res = await fetch(endpoint, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ name: authName, email: authEmail, password: authPw }),
        });
        const json = await res.json();
        if (json.ok) {
          setUser(json.user);
          if (json.preferences) setPrefs(json.preferences);
          setAuthOpen(false);
          setAuthPw('');
          setAuthPwConfirm('');
          if (json.user?.is_owner) loadOwnerSignups();
          pushToast(`Welcome to CRICKETVERSE, ${json.user.name}!`);
        } else {
          setAuthMsg(json.message || 'Authentication failed.');
        }
      };

      const logout = async () => {
        await fetch('/api/auth/logout', { method: 'POST' });
        setUser(null);
        setOwnerInboxOpen(false);
        setOwnerSignups([]);
        setOwnerUnread(0);
      };

      if (loading || !data) {
        return (
          <div className="min-h-screen flex items-center justify-center bg-[#060B17] text-emerald-400 font-bold">
            Loading CRICKETVERSE...
          </div>
        );
      }

      const allMatches = Object.values(data.matches || {});
      const liveMatches = allMatches.filter((m) => m.status === 'LIVE');
      const upcomingMatches = allMatches.filter((m) => m.status === 'UPCOMING');
      const completedMatches = allMatches.filter((m) => m.status === 'COMPLETED');
      const broadcasters = data.broadcasters || [];
      const iplHub = data.ipl_hub || {};
      const wcHub = data.world_cup_hub || {};
      const playersList = data.players || [];

      const cardCls = isDark ? 'bg-[#0B1220] border-slate-800' : 'bg-white border-slate-200 shadow-sm';
      const subCardCls = isDark ? 'bg-slate-900/75 border-slate-800' : 'bg-slate-50 border-slate-200';
      const mutedCls = isDark ? 'text-slate-400' : 'text-slate-600';

      if (!user) {
        return (
          <div className={`min-h-screen flex flex-col justify-center items-center p-4 relative overflow-hidden ${isDark ? 'bg-[#060B17] text-white' : 'bg-slate-50 text-slate-900'}`}>
            <button
              onClick={() => savePrefs({ ...prefs, theme: isDark ? 'Light' : 'Dark' })}
              className={`absolute top-5 right-5 px-3 py-1.5 rounded-xl border text-xs font-bold ${isDark ? 'bg-slate-900 border-slate-700 text-slate-200' : 'bg-white border-slate-300 text-slate-800 shadow-sm'}`}
            >
              {isDark ? '☀️ Light' : '🌙 Dark'}
            </button>

            <div className={`w-full max-w-md rounded-3xl border p-6 sm:p-8 shadow-2xl ${cardCls}`}>
              <div className="text-center mb-6">
                <div className="w-14 h-14 mx-auto rounded-2xl bg-gradient-to-br from-emerald-500 to-teal-700 flex items-center justify-center font-black text-slate-950 text-xl shadow-lg mb-3">
                  CV
                </div>
                <h1 className="text-2xl sm:text-3xl font-black tracking-tight">
                  CRICKET<span className="text-emerald-400">VERSE</span>
                </h1>
                <p className={`text-xs sm:text-sm mt-1.5 ${mutedCls}`}>
                  Live Ball-by-Ball Scoreboard • Live TV Streaming • World Cup &amp; IPL
                </p>
                <div className="mt-3 flex items-center justify-center gap-2">
                  <LivePill text={`${liveMatches.length} MATCHES LIVE NOW`} />
                </div>
              </div>

              <div className="flex gap-2 mb-5">
                <button
                  type="button"
                  onClick={() => { setAuthMode('LOGIN'); setAuthMsg(''); }}
                  className={`flex-1 py-2.5 rounded-xl text-xs font-extrabold transition ${authMode === 'LOGIN' ? 'bg-emerald-500 text-slate-950 shadow' : (isDark ? 'bg-slate-900 text-slate-300 border border-slate-800' : 'bg-slate-100 text-slate-700')}`}
                >
                  🔑 Login
                </button>
                <button
                  type="button"
                  onClick={() => { setAuthMode('SIGNUP'); setAuthMsg(''); }}
                  className={`flex-1 py-2.5 rounded-xl text-xs font-extrabold transition ${authMode === 'SIGNUP' ? 'bg-emerald-500 text-slate-950 shadow' : (isDark ? 'bg-slate-900 text-slate-300 border border-slate-800' : 'bg-slate-100 text-slate-700')}`}
                >
                  📝 Sign Up
                </button>
              </div>

              <form onSubmit={submitAuth} className="space-y-3">
                {authMode === 'SIGNUP' && (
                  <div>
                    <label className={`block text-[11px] font-bold mb-1 ${mutedCls}`}>Full Name</label>
                    <input
                      type="text"
                      required
                      value={authName}
                      onChange={(e) => setAuthName(e.target.value)}
                      placeholder="Enter your full name"
                      className={`w-full rounded-xl border px-3.5 py-2.5 text-sm outline-none focus:border-emerald-500 ${isDark ? 'bg-slate-900 border-slate-700 text-white' : 'bg-white border-slate-300 text-slate-900'}`}
                    />
                  </div>
                )}
                <div>
                  <label className={`block text-[11px] font-bold mb-1 ${mutedCls}`}>Email Address</label>
                  <input
                    type="email"
                    required
                    value={authEmail}
                    onChange={(e) => setAuthEmail(e.target.value)}
                    placeholder="you@example.com"
                    className={`w-full rounded-xl border px-3.5 py-2.5 text-sm outline-none focus:border-emerald-500 ${isDark ? 'bg-slate-900 border-slate-700 text-white' : 'bg-white border-slate-300 text-slate-900'}`}
                  />
                </div>
                <div>
                  <label className={`block text-[11px] font-bold mb-1 ${mutedCls}`}>Password</label>
                  <input
                    type="password"
                    required
                    value={authPw}
                    onChange={(e) => setAuthPw(e.target.value)}
                    placeholder={authMode === 'SIGNUP' ? 'Min 6 characters' : 'Enter your password'}
                    className={`w-full rounded-xl border px-3.5 py-2.5 text-sm outline-none focus:border-emerald-500 ${isDark ? 'bg-slate-900 border-slate-700 text-white' : 'bg-white border-slate-300 text-slate-900'}`}
                  />
                </div>
                {authMode === 'SIGNUP' && (
                  <div>
                    <label className={`block text-[11px] font-bold mb-1 ${mutedCls}`}>Confirm Password</label>
                    <input
                      type="password"
                      required
                      value={authPwConfirm}
                      onChange={(e) => setAuthPwConfirm(e.target.value)}
                      placeholder="Re-enter password"
                      className={`w-full rounded-xl border px-3.5 py-2.5 text-sm outline-none focus:border-emerald-500 ${isDark ? 'bg-slate-900 border-slate-700 text-white' : 'bg-white border-slate-300 text-slate-900'}`}
                    />
                  </div>
                )}
                {authMsg && <div className="text-xs text-red-400 font-semibold">{authMsg}</div>}
                <button
                  type="submit"
                  className="w-full py-3 rounded-xl bg-emerald-500 hover:bg-emerald-400 text-slate-950 font-black text-sm shadow-lg transition mt-2"
                >
                  {authMode === 'LOGIN' ? 'Login to CRICKETVERSE →' : 'Sign Up & Enter CRICKETVERSE →'}
                </button>
              </form>
            </div>
          </div>
        );
      }

      const selectedPlayer = playersList.find((p) => p.player_id === selectedPlayerId) || playersList[0];
      const comparePlayer = playersList.find((p) => p.player_id === comparePlayerId) || playersList[1];

      return (
        <div className="min-h-screen flex flex-col">
          {/* Toasts */}
          <div className="fixed bottom-4 right-4 z-50 space-y-2 max-w-sm">
            {toasts.map((t) => (
              <div key={t.id} className="px-4 py-2.5 rounded-xl bg-slate-900/95 border border-emerald-500/50 text-white text-xs font-semibold shadow-2xl">
                {t.text}
              </div>
            ))}
          </div>

          {/* Sticky Navbar */}
          <header className={`sticky top-0 z-40 border-b backdrop-blur-md ${isDark ? 'bg-[#060B17]/90 border-slate-800/90' : 'bg-white/95 border-slate-200'}`}>
            <div className="max-w-[1440px] mx-auto px-3 sm:px-6 py-2.5 flex flex-wrap items-center justify-between gap-3">
              <div className="flex items-center gap-3 cursor-pointer" onClick={() => setNav('HOME')}>
                <div className="w-9 h-9 rounded-xl bg-gradient-to-br from-emerald-500 to-teal-700 flex items-center justify-center font-black text-slate-950 text-sm shadow">
                  CV
                </div>
                <div>
                  <div className="font-black tracking-tight text-base sm:text-lg leading-none">
                    CRICKET<span className="text-emerald-400">VERSE</span>
                  </div>
                  <div className="text-[10px] text-slate-400 flex items-center gap-1.5 mt-0.5">
                    <span className={`w-1.5 h-1.5 rounded-full ${wsConnected ? 'bg-emerald-400' : 'bg-amber-400'}`}></span>
                    {wsConnected ? 'WebSocket Live Feed Active' : 'Reconnecting Live Feed...'}
                  </div>
                </div>
              </div>

              <nav className="flex items-center gap-1 overflow-x-auto py-1">
                {NAV_ITEMS.map((item) => (
                  <button
                    key={item.id}
                    onClick={() => setNav(item.id)}
                    className={`px-2.5 sm:px-3 py-1.5 rounded-xl text-xs font-extrabold tracking-wide whitespace-nowrap transition ${
                      nav === item.id
                        ? 'bg-emerald-500 text-slate-950 shadow'
                        : isDark ? 'text-slate-300 hover:bg-slate-800/80' : 'text-slate-700 hover:bg-slate-100'
                    }`}
                  >
                    {item.id === 'LIVE' && <span className="inline-block w-1.5 h-1.5 rounded-full bg-red-500 mr-1.5 align-middle"></span>}
                    {item.label}
                  </button>
                ))}
              </nav>

              <div className="flex items-center gap-2">
                <div className="relative">
                  <input
                    type="text"
                    value={searchQuery}
                    onChange={(e) => runGlobalSearch(e.target.value)}
                    placeholder="Search teams, players..."
                    className={`w-40 sm:w-52 rounded-xl border px-3 py-1.5 text-xs outline-none focus:border-emerald-500 ${isDark ? 'bg-slate-900 border-slate-700 text-white' : 'bg-slate-100 border-slate-300 text-slate-900'}`}
                  />
                  {searchResults && (
                    <div className={`absolute left-0 lg:right-0 lg:left-auto mt-1.5 w-80 max-w-[90vw] max-h-96 overflow-y-auto rounded-2xl border p-3 shadow-2xl z-50 ${cardCls}`}>
                      <div className="flex justify-between items-center mb-2">
                        <span className="text-xs font-bold text-emerald-400">Search Results</span>
                        <button onClick={() => { setSearchResults(null); setSearchQuery(''); }} className="text-xs text-slate-400">✕</button>
                      </div>
                      {searchResults.matches?.length > 0 && (
                        <div className="mb-2">
                          <div className="text-[10px] font-bold uppercase text-slate-500 mb-1">Matches</div>
                          {searchResults.matches.map((m) => (
                            <div key={m.match_id} onClick={() => { setActiveMatchId(m.match_id); setNav('LIVE'); setSearchResults(null); }} className="text-xs p-1.5 rounded-lg hover:bg-emerald-500/10 cursor-pointer">
                              {m.title} ({m.status})
                            </div>
                          ))}
                        </div>
                      )}
                      {searchResults.players?.length > 0 && (
                        <div className="mb-2">
                          <div className="text-[10px] font-bold uppercase text-slate-500 mb-1">Players</div>
                          {searchResults.players.map((p) => (
                            <div key={p.player_id} onClick={() => { setSelectedPlayerId(p.player_id); setNav('PLAYERS'); setSearchResults(null); }} className="text-xs p-1.5 rounded-lg hover:bg-emerald-500/10 cursor-pointer">
                              {p.name} • {p.team} ({p.role})
                            </div>
                          ))}
                        </div>
                      )}
                      {searchResults.teams?.length > 0 && (
                        <div>
                          <div className="text-[10px] font-bold uppercase text-slate-500 mb-1">Teams</div>
                          {searchResults.teams.map((t) => (
                            <div key={t.code} onClick={() => { if (t.league === 'IPL') { setSelectedIplTeam(t.code); setNav('IPL'); } else { setNav('WORLD_CUP'); } setSearchResults(null); }} className="text-xs p-1.5 rounded-lg hover:bg-emerald-500/10 cursor-pointer flex items-center gap-2">
                              <TeamCrest code={t.code} size={22} />
                              <span>{t.name} ({t.code})</span>
                            </div>
                          ))}
                        </div>
                      )}
                    </div>
                  )}
                </div>

                <button
                  onClick={() => savePrefs({ ...prefs, theme: isDark ? 'Light' : 'Dark' })}
                  className={`px-2.5 py-1.5 rounded-xl border text-xs font-bold ${isDark ? 'bg-slate-900 border-slate-700 text-slate-200' : 'bg-slate-100 border-slate-300 text-slate-800'}`}
                  title="Toggle Dark / Light Theme"
                >
                  {isDark ? '☀️ Light' : '🌙 Dark'}
                </button>

                {user ? (
                  <div className="flex items-center gap-1.5">
                    {user.is_owner && (
                      <button
                        onClick={() => { setOwnerInboxOpen(true); setOwnerUnread(0); loadOwnerSignups(); }}
                        className="px-2.5 py-1.5 rounded-xl bg-amber-500/15 border border-amber-400/50 text-amber-300 text-xs font-extrabold flex items-center gap-1"
                        title="Owner Sign-Up Alerts"
                      >
                        🔔 Sign-Ups
                        {ownerUnread > 0 && (
                          <span className="px-1.5 py-0.2 rounded-full bg-red-500 text-white text-[10px] font-black">{ownerUnread}</span>
                        )}
                      </button>
                    )}
                    <span className="hidden md:inline text-xs font-bold text-emerald-400">👤 {user.name}</span>
                    <button onClick={logout} className="px-2.5 py-1.5 rounded-xl border border-slate-700 text-xs font-semibold hover:border-red-400">
                      Sign Out
                    </button>
                  </div>
                ) : (
                  <button
                    onClick={() => { setAuthMode('LOGIN'); setAuthOpen(true); }}
                    className="px-3 py-1.5 rounded-xl bg-emerald-500 hover:bg-emerald-400 text-slate-950 font-extrabold text-xs"
                  >
                    Sign In
                  </button>
                )}
              </div>
            </div>

            {/* Top Live Ticker Strip */}
            <div className={`border-t ${isDark ? 'border-slate-800/70 bg-[#040812]' : 'border-slate-200 bg-slate-100/80'}`}>
              <div className="max-w-[1440px] mx-auto px-3 sm:px-6 py-1.5 flex items-center gap-2 overflow-x-auto">
                <LivePill text={`${liveMatches.length} LIVE`} />
                {liveMatches.map((m) => (
                  <button
                    key={m.match_id}
                    onClick={() => { setActiveMatchId(m.match_id); setNav('LIVE'); }}
                    className={`px-2.5 py-1 rounded-lg border text-[11px] whitespace-nowrap flex items-center gap-1.5 transition ${
                      activeMatch?.match_id === m.match_id
                        ? 'border-emerald-500/80 bg-emerald-500/15 text-emerald-300 font-bold'
                        : isDark ? 'border-slate-800 bg-slate-900/70 text-slate-300 hover:border-slate-600' : 'border-slate-300 bg-white text-slate-800'
                    }`}
                  >
                    <TeamCrest code={m.team_a} color={m.team_a_color} secondary={m.team_a_secondary} size={20} />
                    <span className="font-bold">{m.team_a} v {m.team_b}</span>
                    <TeamCrest code={m.team_b} color={m.team_b_color} secondary={m.team_b_secondary} size={20} />
                    <span className="mono text-emerald-400 font-bold">{m.batting_team} {m.runs}/{m.wickets} ({m.overs_str})</span>
                  </button>
                ))}
                <div className="ml-auto flex items-center gap-1.5 shrink-0 pl-2">
                  <a
                    href="https://www.hotstar.com/in/sports/cricket"
                    target="_blank"
                    rel="noreferrer"
                    className="px-2.5 py-1 rounded-lg bg-sky-500/15 hover:bg-sky-500/25 border border-sky-400/50 text-sky-300 text-[11px] font-extrabold whitespace-nowrap transition"
                  >
                    📺 JioHotstar Live ↗
                  </a>
                  <a
                    href="https://www.hotstar.com/in/sports/cricket/highlights"
                    target="_blank"
                    rel="noreferrer"
                    className="px-2.5 py-1 rounded-lg bg-amber-500/15 hover:bg-amber-500/25 border border-amber-400/50 text-amber-300 text-[11px] font-extrabold whitespace-nowrap transition"
                  >
                    🎞️ JioHotstar Highlights ↗
                  </a>
                </div>
              </div>
            </div>
          </header>

          {/* Owner Sign-Up Messages Modal */}
          {ownerInboxOpen && user?.is_owner && (
            <div className="fixed inset-0 z-50 bg-black/75 flex items-center justify-center p-4">
              <div className={`w-full max-w-lg rounded-2xl border p-5 shadow-2xl ${cardCls}`}>
                <div className="flex items-center justify-between mb-3">
                  <div>
                    <h2 className="text-base font-black">🔔 Owner Sign-Up Messages ({ownerSignups.length})</h2>
                    <div className={`text-[11px] ${mutedCls}`}>Private owner inbox — new user registrations appear here live &amp; log to data/signups_log.txt</div>
                  </div>
                  <button onClick={() => setOwnerInboxOpen(false)} className="text-slate-400 hover:text-white text-sm">✕</button>
                </div>
                <div className="max-h-80 overflow-y-auto space-y-2 pr-1">
                  {ownerSignups.length === 0 ? (
                    <div className={`text-xs py-6 text-center ${mutedCls}`}>No sign-ups recorded yet.</div>
                  ) : (
                    ownerSignups.map((rec) => (
                      <div key={rec.user_id + '_' + rec.email} className={`p-3 rounded-xl border ${subCardCls}`}>
                        <div className="text-xs font-extrabold text-emerald-400">🆕 {rec.name} ({rec.email})</div>
                        <div className={`text-[11px] mt-0.5 ${mutedCls}`}>{rec.message}</div>
                      </div>
                    ))
                  )}
                </div>
              </div>
            </div>
          )}

          {/* Auth Modal */}
          {authOpen && (
            <div className="fixed inset-0 z-50 bg-black/75 flex items-center justify-center p-4">
              <div className={`w-full max-w-md rounded-2xl border p-6 shadow-2xl ${cardCls}`}>
                <div className="flex items-center justify-between mb-4">
                  <h2 className="text-lg font-black">CRICKET<span className="text-emerald-400">VERSE</span> Account</h2>
                  <button onClick={() => setAuthOpen(false)} className="text-slate-400 hover:text-white">✕</button>
                </div>
                <div className="flex gap-2 mb-4">
                  <button onClick={() => setAuthMode('LOGIN')} className={`flex-1 py-2 rounded-xl text-xs font-bold ${authMode === 'LOGIN' ? 'bg-emerald-500 text-slate-950' : 'bg-slate-800 text-slate-300'}`}>Sign In</button>
                  <button onClick={() => setAuthMode('SIGNUP')} className={`flex-1 py-2 rounded-xl text-xs font-bold ${authMode === 'SIGNUP' ? 'bg-emerald-500 text-slate-950' : 'bg-slate-800 text-slate-300'}`}>Create Account</button>
                </div>
                <form onSubmit={submitAuth} className="space-y-3">
                  {authMode === 'SIGNUP' && (
                    <input type="text" required value={authName} onChange={(e) => setAuthName(e.target.value)} placeholder="Your Name" className="w-full rounded-xl bg-slate-900 border border-slate-700 px-3 py-2 text-sm text-white" />
                  )}
                  <input type="email" required value={authEmail} onChange={(e) => setAuthEmail(e.target.value)} placeholder="Email Address" className="w-full rounded-xl bg-slate-900 border border-slate-700 px-3 py-2 text-sm text-white" />
                  <input type="password" required value={authPw} onChange={(e) => setAuthPw(e.target.value)} placeholder="Password (min 6 chars)" className="w-full rounded-xl bg-slate-900 border border-slate-700 px-3 py-2 text-sm text-white" />
                  {authMsg && <div className="text-xs text-red-400 font-semibold">{authMsg}</div>}
                  <button type="submit" className="w-full py-2.5 rounded-xl bg-emerald-500 hover:bg-emerald-400 text-slate-950 font-extrabold text-sm">
                    {authMode === 'LOGIN' ? 'Sign In →' : 'Join CRICKETVERSE →'}
                  </button>
                </form>
              </div>
            </div>
          )}

          {/* Main Content */}
          <main className="flex-1 max-w-[1440px] w-full mx-auto px-3 sm:px-6 py-5 space-y-6">

            {/* ==================== HOME ==================== */}
            {nav === 'HOME' && (
              <div className="space-y-6">
                {/* Featured Live Hero */}
                {activeMatch && (
                  <div className={`rounded-3xl border p-5 sm:p-6 bg-gradient-to-br ${isDark ? 'from-[#0D172B] via-[#0B1220] to-[#081512] border-slate-800' : 'from-white via-emerald-50/40 to-slate-100 border-slate-200'} shadow-xl`}>
                    <div className="flex flex-wrap items-center justify-between gap-3 mb-3">
                      <div className="flex items-center gap-2 flex-wrap">
                        <LivePill text={activeMatch.status === 'LIVE' ? `${activeMatch.source === 'SIMULATOR' ? 'BALL-BY-BALL LIVE' : 'LIVE API'}` : activeMatch.status} />
                        <span className="px-2.5 py-0.5 rounded-full text-xs font-bold bg-amber-500/15 text-amber-400 border border-amber-500/30">{activeMatch.league} • {activeMatch.match_format}</span>
                        <span className={`text-xs ${mutedCls}`}>📍 {activeMatch.venue_name}</span>
                      </div>
                      <button onClick={() => setNav('LIVE')} className="px-4 py-1.5 rounded-xl bg-emerald-500 hover:bg-emerald-400 text-slate-950 font-extrabold text-xs">
                        Open Live Centre &amp; Video →
                      </button>
                    </div>
                    <div className="grid grid-cols-1 lg:grid-cols-3 gap-4 items-center">
                      <div className="lg:col-span-2">
                        <div className="flex items-center gap-2.5 mb-2">
                          <TeamCrest code={activeMatch.team_a} color={activeMatch.team_a_color} secondary={activeMatch.team_a_secondary} size={34} />
                          <span className="text-xs font-bold text-slate-400">VS</span>
                          <TeamCrest code={activeMatch.team_b} color={activeMatch.team_b_color} secondary={activeMatch.team_b_secondary} size={34} />
                          <span className="text-xs font-bold uppercase tracking-wider text-emerald-400">{activeMatch.title}</span>
                        </div>
                        <div className="flex flex-wrap items-baseline gap-3">
                          <span className="text-2xl sm:text-4xl font-black">{activeMatch.batting_team_name}</span>
                          <span className="mono text-3xl sm:text-5xl font-black text-emerald-400">{activeMatch.runs}/{activeMatch.wickets}</span>
                          <span className="mono text-base sm:text-lg text-slate-400 font-bold">({activeMatch.overs_str} ov • CRR {activeMatch.crr.toFixed(2)})</span>
                        </div>
                        <div className={`text-sm mt-2 font-medium ${mutedCls}`}>{activeMatch.chase_note}</div>
                        <div className="mt-3 flex flex-wrap items-center gap-1.5">
                          <span className="text-[11px] font-bold uppercase text-slate-400 mr-1">Last 6:</span>
                          {(activeMatch.last_6_balls || []).map((b, i) => <BallBadge key={i} token={b} />)}
                        </div>
                      </div>
                      <div className={`rounded-2xl border p-4 ${subCardCls}`}>
                        <div className="text-[11px] font-bold uppercase text-slate-400 mb-1">Win Probability</div>
                        <div className="flex justify-between mono text-base font-black mb-2">
                          <span style={{ color: activeMatch.team_a_color }}>{activeMatch.team_a} {activeMatch.win_prob_a.toFixed(1)}%</span>
                          <span style={{ color: activeMatch.team_b_color }}>{activeMatch.team_b} {activeMatch.win_prob_b.toFixed(1)}%</span>
                        </div>
                        <div className="h-2.5 rounded-full overflow-hidden flex bg-slate-800">
                          <div style={{ width: `${activeMatch.win_prob_a}%`, background: activeMatch.team_a_color }} className="transition-all duration-300"></div>
                          <div style={{ width: `${activeMatch.win_prob_b}%`, background: activeMatch.team_b_color }} className="transition-all duration-300"></div>
                        </div>
                        {activeMatch.ball_log?.[0] && (
                          <div className="mt-3 text-xs text-slate-300 border-t border-slate-800 pt-2">
                            <span className="font-bold text-red-400">Latest ({activeMatch.ball_log[0].over_ball}): </span>
                            {activeMatch.ball_log[0].commentary}
                          </div>
                        )}
                      </div>
                    </div>
                  </div>
                )}

                {/* Featured Live & Upcoming Grid */}
                <div>
                  <div className="flex items-center justify-between mb-3">
                    <h2 className="text-lg font-black">🔥 Featured Ongoing, Upcoming &amp; Recent Matches</h2>
                    <button onClick={() => setNav('MATCHES')} className="text-xs font-bold text-emerald-400 hover:underline">View All Matches →</button>
                  </div>
                  <div className="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-3 gap-3.5">
                    {[...liveMatches, ...upcomingMatches.slice(0, 2), ...completedMatches.slice(0, 2)].slice(0, 6).map((m) => (
                      <MatchScoreCard
                        key={m.match_id}
                        m={m}
                        isActive={activeMatch?.match_id === m.match_id}
                        isSaved={prefs.saved_matches.includes(m.match_id)}
                        onToggleSave={(id) => toggleArrayPref('saved_matches', id)}
                        onClick={() => { setActiveMatchId(m.match_id); setNav('LIVE'); }}
                        isDark={isDark}
                      />
                    ))}
                  </div>
                </div>

                {/* Featured Video + Points Table Preview */}
                <div className="grid grid-cols-1 lg:grid-cols-12 gap-5">
                  <div className="lg:col-span-7 space-y-3">
                    <div className="flex items-center justify-between">
                      <h2 className="text-lg font-black">📺 Live TV &amp; Featured Broadcast</h2>
                      <button onClick={() => setNav('VIDEOS')} className="text-xs font-bold text-emerald-400 hover:underline">Video Library →</button>
                    </div>
                    <VideoPlayer
                      url={playerUrl}
                      title={playerTitle}
                      broadcasters={broadcasters}
                      isDark={isDark}
                      onCustomPlay={(u) => { setCustomStreamLock(true); setPlayerUrl(u); setPlayerTitle('Custom Stream'); }}
                    />
                  </div>
                  <div className="lg:col-span-5 space-y-3">
                    <div className="flex items-center justify-between">
                      <h2 className="text-lg font-black">🏆 Points Table Preview</h2>
                      <div className="flex gap-2">
                        <button onClick={() => setNav('WORLD_CUP')} className="text-xs font-bold text-emerald-400 hover:underline">World Cup</button>
                        <button onClick={() => setNav('IPL')} className="text-xs font-bold text-sky-400 hover:underline">IPL</button>
                      </div>
                    </div>
                    <div className={`rounded-2xl border p-4 ${cardCls}`}>
                      <div className="text-xs font-bold text-emerald-400 uppercase mb-2">IPL Standings Top 6</div>
                      <table className="w-full text-xs">
                        <thead>
                          <tr className="text-slate-400 border-b border-slate-800">
                            <th className="text-left py-1.5">Team</th>
                            <th className="text-center py-1.5">M</th>
                            <th className="text-center py-1.5">W</th>
                            <th className="text-center py-1.5">PTS</th>
                            <th className="text-right py-1.5">NRR</th>
                          </tr>
                        </thead>
                        <tbody>
                          {(iplHub.points_table || []).slice(0, 6).map((r) => (
                            <tr key={r.code} className="border-b border-slate-800/50">
                              <td className="py-2 font-bold flex items-center gap-2">
                                <span className="text-slate-500 w-4">{r.pos}</span>
                                <TeamCrest code={r.code} color={r.color} size={22} />
                                {r.code}
                              </td>
                              <td className="text-center mono">{r.m}</td>
                              <td className="text-center mono">{r.w}</td>
                              <td className="text-center mono font-extrabold text-emerald-400">{r.pts}</td>
                              <td className="text-right mono text-slate-300">{r.nrr}</td>
                            </tr>
                          ))}
                        </tbody>
                      </table>
                    </div>

                    {/* Personalization Quick Card */}
                    <div className={`rounded-2xl border p-4 ${cardCls}`}>
                      <div className="flex items-center justify-between mb-2">
                        <span className="text-xs font-extrabold uppercase text-amber-400">⭐ My Favourites &amp; Alerts</span>
                        <span className="text-[11px] text-slate-400">{prefs.fav_teams.length} teams • {prefs.fav_players.length} players</span>
                      </div>
                      <div className="flex flex-wrap gap-1.5 mb-2.5">
                        {prefs.fav_teams.map((t) => (
                          <span key={t} className="inline-flex items-center gap-1.5 px-2 py-0.5 rounded-full text-[11px] font-bold bg-emerald-500/15 text-emerald-400 border border-emerald-500/30">
                            <TeamCrest code={t} size={16} /> {t}
                          </span>
                        ))}
                        {prefs.fav_players.map((p) => (
                          <span key={p} className="px-2 py-0.5 rounded-full text-[11px] font-bold bg-sky-500/15 text-sky-400 border border-sky-500/30">{p}</span>
                        ))}
                      </div>
                      <div className="flex flex-wrap gap-3 text-[11px]">
                        <label className="flex items-center gap-1 cursor-pointer">
                          <input type="checkbox" checked={prefs.notify_wickets} onChange={(e) => savePrefs({ ...prefs, notify_wickets: e.target.checked })} /> Wicket alerts
                        </label>
                        <label className="flex items-center gap-1 cursor-pointer">
                          <input type="checkbox" checked={prefs.notify_innings} onChange={(e) => savePrefs({ ...prefs, notify_innings: e.target.checked })} /> Innings break
                        </label>
                        <label className="flex items-center gap-1 cursor-pointer">
                          <input type="checkbox" checked={prefs.notify_results} onChange={(e) => savePrefs({ ...prefs, notify_results: e.target.checked })} /> Match results
                        </label>
                      </div>
                    </div>
                  </div>
                </div>

                {/* Trending Highlights + News */}
                <div className="grid grid-cols-1 lg:grid-cols-2 gap-5">
                  <div className={`rounded-2xl border p-4 ${cardCls}`}>
                    <div className="flex items-center justify-between mb-3">
                      <h3 className="font-black text-base">🎞️ Trending Match Highlights</h3>
                      <button onClick={() => setNav('VIDEOS')} className="text-xs font-bold text-emerald-400">All Videos →</button>
                    </div>
                    <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
                      {videos.slice(0, 4).map((v) => (
                        <div key={v.video_id} onClick={() => { setCustomStreamLock(true); setPlayerUrl(v.url); setPlayerTitle(v.title); setNav('VIDEOS'); }} className={`rounded-xl border overflow-hidden cursor-pointer hover:border-emerald-500/60 transition ${subCardCls}`}>
                          <img src={v.thumbnail_url} alt={v.title} className="w-full h-28 object-cover" />
                          <div className="p-2.5">
                            <div className="text-[10px] text-emerald-400 font-bold">{v.category} • {v.duration}</div>
                            <div className="text-xs font-bold line-clamp-2 mt-0.5">{v.title}</div>
                          </div>
                        </div>
                      ))}
                    </div>
                  </div>
                  <div className={`rounded-2xl border p-4 ${cardCls}`}>
                    <div className="flex items-center justify-between mb-3">
                      <h3 className="font-black text-base">📰 Latest Cricket News</h3>
                      <button onClick={() => setNav('NEWS')} className="text-xs font-bold text-emerald-400">News Desk →</button>
                    </div>
                    <div className="space-y-2.5">
                      {newsItems.slice(0, 5).map((n) => (
                        <div key={n.id} className={`p-3 rounded-xl border ${subCardCls}`}>
                          <div className="flex items-center justify-between text-[10px] text-emerald-400 font-bold mb-1">
                            <span>{n.category} • {n.source}</span>
                            <span className="text-slate-400">{n.published}</span>
                          </div>
                          <div className="text-xs font-bold">{n.title}</div>
                          <div className={`text-[11px] mt-1 line-clamp-2 ${mutedCls}`}>{n.summary}</div>
                        </div>
                      ))}
                    </div>
                  </div>
                </div>
              </div>
            )}

            {/* ==================== LIVE SCOREBOARD & LIVE TV ==================== */}
            {nav === 'LIVE' && activeMatch && (
              <div className="space-y-5">
                {/* Match Selector Strip */}
                <div className="flex items-center gap-2 overflow-x-auto pb-1">
                  {allMatches.map((m) => (
                    <button
                      key={m.match_id}
                      onClick={() => setActiveMatchId(m.match_id)}
                      className={`px-3 py-2 rounded-xl border text-xs whitespace-nowrap transition ${
                        activeMatch.match_id === m.match_id
                          ? 'bg-emerald-500/15 border-emerald-500 text-emerald-300 font-bold'
                          : isDark ? 'bg-[#0B1220] border-slate-800 text-slate-300' : 'bg-white border-slate-200 text-slate-700'
                      }`}
                    >
                      {m.status === 'LIVE' ? '🔴 ' : (m.status === 'UPCOMING' ? '🕒 ' : '✓ ')}
                      {m.team_a} vs {m.team_b}
                    </button>
                  ))}
                </div>

                {/* Live Scoreboard Hero */}
                <div className={`rounded-3xl border p-5 ${cardCls}`}>
                  <div className="flex flex-wrap items-center justify-between gap-3">
                    <div className="flex items-center gap-2 flex-wrap">
                      <LivePill text={activeMatch.status === 'LIVE' ? 'LIVE' : activeMatch.status} pulse={activeMatch.status === 'LIVE'} />
                      <span className="text-xs font-bold px-2.5 py-0.5 rounded-full bg-slate-800 text-slate-200">{activeMatch.league} • {activeMatch.match_format}</span>
                      <span className={`text-xs ${mutedCls}`}>📍 {activeMatch.venue_name}</span>
                    </div>
                    <div className="flex flex-wrap items-center gap-1.5">
                      {activeMatch.source === 'SIMULATOR' && (
                        <>
                          <button onClick={() => matchControl('step_ball')} className="px-2.5 py-1 rounded-lg bg-emerald-500 hover:bg-emerald-400 text-slate-950 font-bold text-xs">+1 Ball</button>
                          <button onClick={() => matchControl('advance_over')} className="px-2.5 py-1 rounded-lg bg-slate-800 hover:bg-slate-700 text-white border border-slate-700 text-xs font-semibold">+1 Over</button>
                          <button onClick={() => matchControl('toggle_auto')} className="px-2.5 py-1 rounded-lg bg-slate-800 hover:bg-slate-700 text-white border border-slate-700 text-xs font-semibold">{autoLive ? '⏸ Pause Auto' : '🔴 Auto Live'}</button>
                          <button onClick={() => matchControl('reset')} className="px-2.5 py-1 rounded-lg bg-slate-800 hover:bg-slate-700 text-slate-300 border border-slate-700 text-xs">Reset</button>
                        </>
                      )}
                      {activeMatch.source !== 'SIMULATOR' && (
                        <button onClick={() => matchControl('sync_api')} className="px-3 py-1 rounded-lg bg-emerald-500 text-slate-950 font-bold text-xs">🔄 Sync Live API</button>
                      )}
                      <button
                        onClick={() => toggleArrayPref('reminders', activeMatch.match_id)}
                        className={`px-2.5 py-1 rounded-lg border text-xs font-semibold ${prefs.reminders.includes(activeMatch.match_id) ? 'border-amber-400 text-amber-400' : 'border-slate-700 text-slate-400'}`}
                      >
                        {prefs.reminders.includes(activeMatch.match_id) ? '🔔 Reminder On' : '🔕 Remind Me'}
                      </button>
                    </div>
                  </div>

                  <div className="grid grid-cols-1 lg:grid-cols-3 gap-4 mt-4 items-center">
                    <div className="lg:col-span-2">
                      <div className="flex items-center gap-3 mb-1">
                        <TeamCrest code={activeMatch.team_a} color={activeMatch.team_a_color} secondary={activeMatch.team_a_secondary} size={36} />
                        <span className="font-bold text-sm text-slate-400">vs</span>
                        <TeamCrest code={activeMatch.team_b} color={activeMatch.team_b_color} secondary={activeMatch.team_b_secondary} size={36} />
                        <span className="text-sm font-bold text-slate-300">{activeMatch.title}</span>
                      </div>
                      <div className="flex flex-wrap items-baseline gap-3 mt-2">
                        <span className="text-2xl sm:text-3xl font-black">{activeMatch.batting_team_name}</span>
                        <span className="mono text-4xl sm:text-5xl font-black text-emerald-400">{activeMatch.runs}/{activeMatch.wickets}</span>
                        <span className="mono text-base sm:text-lg text-slate-400 font-bold">({activeMatch.overs_str} Overs • CRR {activeMatch.crr.toFixed(2)})</span>
                      </div>
                      <div className="text-sm font-semibold text-amber-300 mt-1.5">{activeMatch.chase_note}</div>
                      <div className="text-xs text-slate-400 mt-1">
                        Partnership: <b className="text-white">{activeMatch.partnership_runs} ({activeMatch.partnership_balls})</b> • Extras: <b className="text-white">{activeMatch.extras_runs}</b> (wd {activeMatch.wides}, nb {activeMatch.no_balls})
                      </div>
                    </div>
                    <div className={`rounded-2xl border p-4 ${subCardCls}`}>
                      <div className="flex justify-between items-center text-[11px] font-bold uppercase text-slate-400 mb-2">
                        <span>Last 6 Balls</span>
                        <span>Win Prob</span>
                      </div>
                      <div className="flex items-center gap-1.5 mb-3">
                        {(activeMatch.last_6_balls || []).map((b, i) => <BallBadge key={i} token={b} large />)}
                      </div>
                      <div className="flex justify-between mono text-sm font-black mb-1.5">
                        <span style={{ color: activeMatch.team_a_color }}>{activeMatch.team_a} {activeMatch.win_prob_a.toFixed(1)}%</span>
                        <span style={{ color: activeMatch.team_b_color }}>{activeMatch.team_b} {activeMatch.win_prob_b.toFixed(1)}%</span>
                      </div>
                      <div className="h-2 rounded-full overflow-hidden flex bg-slate-800">
                        <div style={{ width: `${activeMatch.win_prob_a}%`, background: activeMatch.team_a_color }} className="transition-all"></div>
                        <div style={{ width: `${activeMatch.win_prob_b}%`, background: activeMatch.team_b_color }} className="transition-all"></div>
                      </div>
                    </div>
                  </div>
                </div>

                {/* Live Video + Ball-by-Ball Commentary Split */}
                <div className="grid grid-cols-1 xl:grid-cols-12 gap-5">
                  <div className="xl:col-span-7 space-y-3">
                    <VideoPlayer
                      url={playerUrl}
                      title={playerTitle}
                      broadcasters={broadcasters}
                      isDark={isDark}
                      onCustomPlay={(u) => { setCustomStreamLock(true); setPlayerUrl(u); setPlayerTitle(`Live Stream — ${activeMatch.title}`); }}
                    />
                    <div className={`rounded-2xl border p-3.5 ${cardCls}`}>
                      <div className="flex flex-wrap items-center justify-between gap-2 mb-2">
                        <span className="text-xs font-extrabold uppercase text-red-400">🔴 Live Streams &amp; Match Channels ({activeMatch.team_a} vs {activeMatch.team_b})</span>
                        <button onClick={() => loadStreamsForMatch(activeMatch)} className="text-xs font-bold text-emerald-400 hover:underline">🔄 Refresh Streams</button>
                      </div>
                      {liveStreams.length > 0 ? (
                        <div className="grid grid-cols-1 sm:grid-cols-3 gap-2 mb-3">
                          {liveStreams.slice(0, 3).map((stItem) => (
                            <button
                              key={stItem.video_id}
                              onClick={() => { setCustomStreamLock(true); setPlayerUrl(stItem.url); setPlayerTitle(`🔴 LIVE: ${stItem.title} — ${stItem.channel_name}`); }}
                              className={`text-left p-2 rounded-xl border text-xs transition ${playerUrl === stItem.url ? 'border-emerald-500 bg-emerald-500/15' : subCardCls}`}
                            >
                              <div className="text-[10px] font-bold text-red-400">LIVE • {stItem.channel_name}</div>
                              <div className="font-semibold line-clamp-2 mt-0.5">{stItem.title}</div>
                            </button>
                          ))}
                        </div>
                      ) : (
                        <div className={`text-xs mb-2.5 ${mutedCls}`}>No open YouTube Live embed matched this fixture right now — use official licensed portals below or paste a stream URL above.</div>
                      )}
                      <div className="grid grid-cols-2 sm:grid-cols-3 gap-2">
                        {broadcasters.map((b) => (
                          <a key={b.name} href={b.url} target="_blank" rel="noreferrer" className={`p-2.5 rounded-xl border hover:border-emerald-500/60 transition block ${subCardCls}`}>
                            <div className="text-xs font-extrabold text-emerald-400 truncate">{b.name} ↗</div>
                            <div className="text-[10px] text-slate-400 truncate">{b.region}</div>
                          </a>
                        ))}
                      </div>
                    </div>
                  </div>

                  {/* Ball-by-Ball & Full Scorecard */}
                  <div className={`xl:col-span-5 rounded-2xl border p-4 flex flex-col ${cardCls}`}>
                    <div className="flex items-center gap-1.5 mb-3 border-b border-slate-800 pb-2">
                      {[
                        { id: 'BALLS', label: 'Ball-by-Ball' },
                        { id: 'CREASE', label: 'At Crease' },
                        { id: 'SCORECARD', label: 'Full Scorecard' },
                      ].map((t) => (
                        <button
                          key={t.id}
                          onClick={() => setScoreTab(t.id)}
                          className={`px-3 py-1.5 rounded-xl text-xs font-bold transition ${scoreTab === t.id ? 'bg-emerald-500 text-slate-950' : 'text-slate-400 hover:text-white'}`}
                        >
                          {t.label}
                        </button>
                      ))}
                    </div>

                    {scoreTab === 'BALLS' && (
                      <div className="space-y-2 max-h-[560px] overflow-y-auto pr-1">
                        {(activeMatch.ball_log || []).length === 0 ? (
                          <div className="text-xs text-slate-400 py-6 text-center">No ball-by-ball entries for this API fixture yet.</div>
                        ) : (
                          activeMatch.ball_log.map((ev, idx) => (
                            <div key={idx} className={`p-2.5 rounded-xl border flex items-start gap-2.5 ${ev.is_wicket ? 'border-red-500/40 bg-red-500/5' : (ev.is_six || ev.is_four ? 'border-emerald-500/40 bg-emerald-500/5' : subCardCls)}`}>
                              <BallBadge token={ev.is_wicket ? 'W' : (ev.is_extra ? `${ev.runs}ex` : (ev.runs === 0 ? '•' : ev.runs))} />
                              <div className="min-w-0 flex-1">
                                <div className="flex items-center justify-between text-[11px] font-bold">
                                  <span className="mono text-emerald-400">Inn {ev.innings} • {ev.over_ball}</span>
                                  <span className="text-slate-400">{ev.batter} vs {ev.bowler}</span>
                                </div>
                                <div className="text-xs mt-0.5 leading-snug">{ev.commentary}</div>
                              </div>
                            </div>
                          ))
                        )}
                      </div>
                    )}

                    {scoreTab === 'CREASE' && (
                      <div className="space-y-4">
                        <div>
                          <div className="text-xs font-extrabold uppercase text-emerald-400 mb-2">Batters at the Crease</div>
                          <table className="w-full text-xs">
                            <thead>
                              <tr className="text-slate-400 border-b border-slate-800">
                                <th className="text-left py-1.5">Batter</th>
                                <th className="text-right py-1.5">R</th>
                                <th className="text-right py-1.5">B</th>
                                <th className="text-right py-1.5">4s/6s</th>
                                <th className="text-right py-1.5">SR</th>
                              </tr>
                            </thead>
                            <tbody>
                              {(activeMatch.batters || []).filter((b) => b.name === activeMatch.striker || b.name === activeMatch.non_striker || !b.out).slice(0, 4).map((b) => (
                                <tr key={b.name} className="border-b border-slate-800/50">
                                  <td className="py-2 font-bold">{b.name}{b.name === activeMatch.striker ? ' *' : ''}</td>
                                  <td className="text-right mono font-black text-emerald-400">{b.runs}</td>
                                  <td className="text-right mono">{b.balls}</td>
                                  <td className="text-right mono">{b.fours}/{b.sixes}</td>
                                  <td className="text-right mono">{b.strike_rate}</td>
                                </tr>
                              ))}
                            </tbody>
                          </table>
                        </div>
                        <div>
                          <div className="text-xs font-extrabold uppercase text-sky-400 mb-2">Current Bowling Attack</div>
                          <table className="w-full text-xs">
                            <thead>
                              <tr className="text-slate-400 border-b border-slate-800">
                                <th className="text-left py-1.5">Bowler</th>
                                <th className="text-right py-1.5">O</th>
                                <th className="text-right py-1.5">R</th>
                                <th className="text-right py-1.5">W</th>
                                <th className="text-right py-1.5">Econ</th>
                              </tr>
                            </thead>
                            <tbody>
                              {(activeMatch.bowlers || []).filter((bw) => bw.balls > 0 || bw.name === activeMatch.current_bowler).slice(0, 5).map((bw) => (
                                <tr key={bw.name} className="border-b border-slate-800/50">
                                  <td className="py-2 font-bold">{bw.name}{bw.name === activeMatch.current_bowler ? ' *' : ''}</td>
                                  <td className="text-right mono">{bw.overs_str}</td>
                                  <td className="text-right mono">{bw.runs}</td>
                                  <td className="text-right mono font-black text-red-400">{bw.wickets}</td>
                                  <td className="text-right mono">{bw.economy}</td>
                                </tr>
                              ))}
                            </tbody>
                          </table>
                        </div>
                        {activeMatch.fall_of_wickets?.length > 0 && (
                          <div>
                            <div className="text-xs font-extrabold uppercase text-red-400 mb-1.5">Fall of Wickets</div>
                            <div className="flex flex-wrap gap-1.5">
                              {activeMatch.fall_of_wickets.map((fw, i) => (
                                <span key={i} className="px-2 py-1 rounded-lg bg-red-500/10 border border-red-500/30 text-[11px] mono">{fw}</span>
                              ))}
                            </div>
                          </div>
                        )}
                      </div>
                    )}

                    {scoreTab === 'SCORECARD' && (
                      <div className="space-y-4 max-h-[560px] overflow-y-auto pr-1">
                        <table className="w-full text-xs">
                          <thead>
                            <tr className="text-slate-400 border-b border-slate-800">
                              <th className="text-left py-1.5">Batter</th>
                              <th className="text-left py-1.5">Status</th>
                              <th className="text-right py-1.5">R</th>
                              <th className="text-right py-1.5">B</th>
                              <th className="text-right py-1.5">SR</th>
                            </tr>
                          </thead>
                          <tbody>
                            {(activeMatch.batters || []).map((b) => (
                              <tr key={b.name} className="border-b border-slate-800/50">
                                <td className="py-1.5 font-bold">{b.name}{b.name === activeMatch.striker ? ' *' : ''}</td>
                                <td className="py-1.5 text-slate-400">{b.dismissal}</td>
                                <td className="text-right mono font-bold text-emerald-400">{b.runs}</td>
                                <td className="text-right mono">{b.balls}</td>
                                <td className="text-right mono">{b.strike_rate}</td>
                              </tr>
                            ))}
                          </tbody>
                        </table>
                        <table className="w-full text-xs">
                          <thead>
                            <tr className="text-slate-400 border-b border-slate-800">
                              <th className="text-left py-1.5">Bowler</th>
                              <th className="text-right py-1.5">O</th>
                              <th className="text-right py-1.5">R</th>
                              <th className="text-right py-1.5">W</th>
                              <th className="text-right py-1.5">Econ</th>
                            </tr>
                          </thead>
                          <tbody>
                            {(activeMatch.bowlers || []).filter((bw) => bw.balls > 0).map((bw) => (
                              <tr key={bw.name} className="border-b border-slate-800/50">
                                <td className="py-1.5 font-bold">{bw.name}</td>
                                <td className="text-right mono">{bw.overs_str}</td>
                                <td className="text-right mono">{bw.runs}</td>
                                <td className="text-right mono font-bold text-red-400">{bw.wickets}</td>
                                <td className="text-right mono">{bw.economy}</td>
                              </tr>
                            ))}
                          </tbody>
                        </table>
                      </div>
                    )}
                  </div>
                </div>
              </div>
            )}

            {/* ==================== WORLD CUP ==================== */}
            {nav === 'WORLD_CUP' && (
              <div className="space-y-5">
                <div className="flex flex-wrap items-center justify-between gap-3">
                  <div>
                    <h1 className="text-2xl font-black">🌍 ICC World Cup Hub</h1>
                    <p className={`text-xs ${mutedCls}`}>Men's CWC, Women's CWC, T20 World Cup, Live Qualifier Play-offs &amp; Upcoming Roadmap</p>
                  </div>
                  <div className="flex flex-wrap gap-1.5">
                    {(wcHub.editions || []).map((ed) => (
                      <button
                        key={ed.key}
                        onClick={() => setWcTab(ed.key)}
                        className={`px-3 py-1.5 rounded-xl text-xs font-bold transition ${wcTab === ed.key ? 'bg-emerald-500 text-slate-950' : 'bg-slate-800/80 text-slate-300'}`}
                      >
                        {ed.title}
                      </button>
                    ))}
                  </div>
                </div>

                {(() => {
                  const ed = (wcHub.editions || []).find((e) => e.key === wcTab) || wcHub.editions?.[0];
                  if (!ed) return null;
                  return (
                    <div className="space-y-5">
                      <div className={`rounded-2xl border p-5 ${cardCls}`}>
                        <div className="flex items-center gap-2 mb-1">
                          <span className="px-2.5 py-0.5 rounded-full text-[11px] font-bold bg-emerald-500/15 text-emerald-400 border border-emerald-500/30">{ed.tag}</span>
                          <span className={`text-xs ${mutedCls}`}>Host: {ed.host}</span>
                        </div>
                        <h2 className="text-xl font-black">{ed.title}</h2>
                        <p className={`text-sm mt-1 ${mutedCls}`}>{ed.summary}</p>
                      </div>

                      <div className="grid grid-cols-1 lg:grid-cols-2 gap-5">
                        {ed.standings?.length > 0 && (
                          <div className={`rounded-2xl border p-4 ${cardCls}`}>
                            <h3 className="font-black text-sm mb-3">📊 Points Table &amp; NRR</h3>
                            <table className="w-full text-xs">
                              <thead>
                                <tr className="text-slate-400 border-b border-slate-800">
                                  <th className="text-left py-1.5">Team</th>
                                  <th className="text-center py-1.5">M</th>
                                  <th className="text-center py-1.5">W</th>
                                  <th className="text-center py-1.5">L</th>
                                  <th className="text-center py-1.5">PTS</th>
                                  <th className="text-right py-1.5">NRR</th>
                                </tr>
                              </thead>
                              <tbody>
                                {ed.standings.map((r) => (
                                  <tr key={r.code} className="border-b border-slate-800/50">
                                    <td className="py-2 font-bold flex items-center gap-2">
                                      <span className="text-slate-500 w-4">{r.pos}</span>
                                      <TeamCrest code={r.code} size={22} />
                                      <span>{r.team} ({r.code})</span>
                                    </td>
                                    <td className="text-center mono">{r.m}</td>
                                    <td className="text-center mono">{r.w}</td>
                                    <td className="text-center mono">{r.l}</td>
                                    <td className="text-center mono font-black text-emerald-400">{r.pts}</td>
                                    <td className="text-right mono">{r.nrr}</td>
                                  </tr>
                                ))}
                              </tbody>
                            </table>
                          </div>
                        )}

                        <div className={`rounded-2xl border p-4 ${cardCls}`}>
                          <h3 className="font-black text-sm mb-3">📅 Fixtures &amp; Results</h3>
                          <div className="space-y-2">
                            {(ed.fixtures || []).map((fx) => (
                              <div
                                key={fx.match_id}
                                onClick={() => { if (data.matches[fx.match_id]) { setActiveMatchId(fx.match_id); setNav('LIVE'); } }}
                                className={`p-3 rounded-xl border flex items-center justify-between cursor-pointer hover:border-emerald-500/60 ${subCardCls}`}
                              >
                                <div>
                                  <div className="font-bold text-xs">{fx.match}</div>
                                  <div className={`text-[11px] ${mutedCls}`}>{fx.venue}</div>
                                </div>
                                <span className={`text-[11px] font-bold px-2.5 py-0.5 rounded-full ${fx.status === 'LIVE' ? 'bg-red-500/20 text-red-400' : 'bg-slate-800 text-slate-300'}`}>{fx.status}</span>
                              </div>
                            ))}
                          </div>
                        </div>
                      </div>

                      {(ed.top_scorers?.length > 0 || ed.top_wickets?.length > 0) && (
                        <div className="grid grid-cols-1 md:grid-cols-2 gap-5">
                          <div className={`rounded-2xl border p-4 ${cardCls}`}>
                            <h3 className="font-black text-sm mb-2">🏏 Top Run Scorers</h3>
                            {ed.top_scorers.map((s, i) => (
                              <div key={s.player} className="flex justify-between items-center py-2 border-b border-slate-800/50 text-xs">
                                <span className="font-bold flex items-center gap-2"><TeamCrest code={s.team} size={20} /> {i + 1}. {s.player} ({s.team})</span>
                                <span className="mono text-emerald-400 font-black">{s.runs} runs (SR {s.sr})</span>
                              </div>
                            ))}
                          </div>
                          <div className={`rounded-2xl border p-4 ${cardCls}`}>
                            <h3 className="font-black text-sm mb-2">🎳 Top Wicket Takers</h3>
                            {ed.top_wickets.map((w, i) => (
                              <div key={w.player} className="flex justify-between items-center py-2 border-b border-slate-800/50 text-xs">
                                <span className="font-bold flex items-center gap-2"><TeamCrest code={w.team} size={20} /> {i + 1}. {w.player} ({w.team})</span>
                                <span className="mono text-red-400 font-black">{w.wickets} wkts (Econ {w.econ})</span>
                              </div>
                            ))}
                          </div>
                        </div>
                      )}

                      <div className={`rounded-2xl border p-4 ${cardCls}`}>
                        <h3 className="font-black text-sm mb-3">👥 World Cup Team Squads</h3>
                        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3">
                          {Object.entries(wcHub.squads || {}).map(([code, sq]) => (
                            <div key={code} className={`p-3 rounded-xl border ${subCardCls}`}>
                              <div className="font-black text-xs text-emerald-400 mb-2 flex items-center gap-2">
                                <TeamCrest code={code} size={24} />
                                <span>{code} Squad</span>
                              </div>
                              <div className="space-y-1">
                                {sq.map((p) => (
                                  <div key={p.player_id} onClick={() => { setSelectedPlayerId(p.player_id); setNav('PLAYERS'); }} className="text-[11px] flex justify-between cursor-pointer hover:text-emerald-400">
                                    <span>{p.name}</span>
                                    <span className="text-slate-500">{p.role}</span>
                                  </div>
                                ))}
                              </div>
                            </div>
                          ))}
                        </div>
                      </div>
                    </div>
                  );
                })()}
              </div>
            )}

            {/* ==================== IPL ==================== */}
            {nav === 'IPL' && (
              <div className="space-y-5">
                <div className="flex flex-wrap items-center justify-between gap-3">
                  <div>
                    <h1 className="text-2xl font-black">⚡ IPL T20 Centre</h1>
                    <p className={`text-xs ${mutedCls}`}>All 10 Franchises, Points Table, Orange &amp; Purple Cap, Leaderboards &amp; Team Pages</p>
                  </div>
                  <div className="flex flex-wrap gap-1.5">
                    {[
                      { id: 'POINTS', label: 'Points Table & Schedule' },
                      { id: 'CAPS', label: 'Orange & Purple Cap' },
                      { id: 'TEAMS', label: 'Franchise Team Page' },
                    ].map((t) => (
                      <button
                        key={t.id}
                        onClick={() => setIplTab(t.id)}
                        className={`px-3 py-1.5 rounded-xl text-xs font-bold ${iplTab === t.id ? 'bg-emerald-500 text-slate-950' : 'bg-slate-800 text-slate-300'}`}
                      >
                        {t.label}
                      </button>
                    ))}
                  </div>
                </div>

                {/* All 10 IPL Team Strip */}
                <div className="grid grid-cols-2 sm:grid-cols-5 lg:grid-cols-10 gap-2">
                  {(iplHub.teams || []).map((t) => (
                    <button
                      key={t.code}
                      onClick={() => { setSelectedIplTeam(t.code); setIplTab('TEAMS'); }}
                      className={`p-2.5 rounded-2xl border flex flex-col items-center gap-1.5 transition ${selectedIplTeam === t.code && iplTab === 'TEAMS' ? 'border-emerald-500 bg-emerald-500/15' : cardCls}`}
                    >
                      <TeamCrest code={t.code} color={t.primary_color} secondary={t.secondary_color} size={42} />
                      <span className="text-[11px] font-extrabold">{t.code}</span>
                    </button>
                  ))}
                </div>

                {iplTab === 'POINTS' && (
                  <div className="grid grid-cols-1 lg:grid-cols-12 gap-5">
                    <div className={`lg:col-span-7 rounded-2xl border p-4 overflow-x-auto ${cardCls}`}>
                      <h3 className="font-black text-base mb-3">IPL Points Table</h3>
                      <table className="w-full text-xs">
                        <thead>
                          <tr className="text-slate-400 border-b border-slate-800">
                            <th className="text-left py-2">#</th>
                            <th className="text-left py-2">Team</th>
                            <th className="text-center py-2">M</th>
                            <th className="text-center py-2">W</th>
                            <th className="text-center py-2">L</th>
                            <th className="text-center py-2">PTS</th>
                            <th className="text-right py-2">NRR</th>
                          </tr>
                        </thead>
                        <tbody>
                          {(iplHub.points_table || []).map((r) => (
                            <tr key={r.code} onClick={() => { setSelectedIplTeam(r.code); setIplTab('TEAMS'); }} className="border-b border-slate-800/50 cursor-pointer hover:bg-emerald-500/5">
                              <td className="py-2.5 mono text-slate-400">{r.pos}</td>
                              <td className="py-2.5 font-bold flex items-center gap-2">
                                <TeamCrest code={r.code} color={r.color} size={24} />
                                {r.team}
                              </td>
                              <td className="text-center mono">{r.m}</td>
                              <td className="text-center mono">{r.w}</td>
                              <td className="text-center mono">{r.l}</td>
                              <td className="text-center mono font-black text-emerald-400">{r.pts}</td>
                              <td className="text-right mono">{r.nrr}</td>
                            </tr>
                          ))}
                        </tbody>
                      </table>
                    </div>
                    <div className={`lg:col-span-5 rounded-2xl border p-4 ${cardCls}`}>
                      <h3 className="font-black text-base mb-3">IPL Schedule &amp; Live Matches</h3>
                      <div className="space-y-2.5">
                        {(iplHub.schedule || []).map((s) => (
                          <div key={s.id} onClick={() => { if (data.matches[s.id]) { setActiveMatchId(s.id); setNav('LIVE'); } }} className={`p-3 rounded-xl border flex justify-between items-center cursor-pointer hover:border-emerald-500/60 ${subCardCls}`}>
                            <div>
                              <div className="font-bold text-xs">{s.match}</div>
                              <div className={`text-[11px] ${mutedCls}`}>{s.venue}</div>
                            </div>
                            <span className={`text-[10px] font-bold px-2 py-0.5 rounded-full ${s.status === 'LIVE' ? 'bg-red-500/20 text-red-400' : 'bg-slate-800 text-slate-300'}`}>{s.date}</span>
                          </div>
                        ))}
                      </div>
                    </div>
                  </div>
                )}

                {iplTab === 'CAPS' && (
                  <div className="grid grid-cols-1 md:grid-cols-2 gap-5">
                    <div className={`rounded-2xl border p-4 ${cardCls}`}>
                      <h3 className="font-black text-base text-orange-400 mb-3">🧢 Orange Cap (Top Run Scorers)</h3>
                      {(iplHub.orange_cap || []).map((p) => (
                        <div key={p.player} className="flex justify-between items-center py-2 border-b border-slate-800/50 text-xs">
                          <span className="font-bold flex items-center gap-2"><TeamCrest code={p.team} size={20} /> {p.rank}. {p.player} ({p.team})</span>
                          <span className="mono font-black text-orange-400">{p.runs} runs • SR {p.sr}</span>
                        </div>
                      ))}
                      <h4 className="font-extrabold text-xs uppercase text-slate-400 mt-4 mb-2">Most Sixes &amp; Highest Scores</h4>
                      {(iplHub.most_sixes || []).map((x) => (
                        <div key={x.player} className="flex justify-between items-center py-1 text-xs">
                          <span className="flex items-center gap-2"><TeamCrest code={x.team} size={18} /> {x.player} ({x.team})</span>
                          <span className="mono font-bold text-emerald-400">{x.sixes} sixes</span>
                        </div>
                      ))}
                    </div>
                    <div className={`rounded-2xl border p-4 ${cardCls}`}>
                      <h3 className="font-black text-base text-purple-400 mb-3">🧢 Purple Cap (Top Wicket Takers)</h3>
                      {(iplHub.purple_cap || []).map((p) => (
                        <div key={p.player} className="flex justify-between items-center py-2 border-b border-slate-800/50 text-xs">
                          <span className="font-bold flex items-center gap-2"><TeamCrest code={p.team} size={20} /> {p.rank}. {p.player} ({p.team})</span>
                          <span className="mono font-black text-purple-400">{p.wickets} wkts • Best {p.best}</span>
                        </div>
                      ))}
                      <h4 className="font-extrabold text-xs uppercase text-slate-400 mt-4 mb-2">Most Fours &amp; Best Bowling</h4>
                      {(iplHub.most_fours || []).map((x) => (
                        <div key={x.player} className="flex justify-between items-center py-1 text-xs">
                          <span className="flex items-center gap-2"><TeamCrest code={x.team} size={18} /> {x.player} ({x.team})</span>
                          <span className="mono font-bold text-sky-400">{x.fours} fours</span>
                        </div>
                      ))}
                    </div>
                  </div>
                )}

                {iplTab === 'TEAMS' && (() => {
                  const tm = (iplHub.teams || []).find((t) => t.code === selectedIplTeam) || iplHub.teams?.[0];
                  if (!tm) return null;
                  return (
                    <div className={`rounded-3xl border p-5 ${cardCls}`}>
                      <div className="flex flex-wrap items-center justify-between gap-3 mb-4">
                        <div className="flex items-center gap-3">
                          <TeamCrest code={tm.code} color={tm.primary_color} size={48} />
                          <div>
                            <h2 className="text-xl font-black">{tm.name}</h2>
                            <div className={`text-xs ${mutedCls}`}>Home City: {tm.city} • Win Rate: {tm.win_pct}% • Avg 1st Inn: {tm.avg_first}</div>
                          </div>
                        </div>
                        <button onClick={() => toggleArrayPref('fav_teams', tm.code)} className={`px-3.5 py-1.5 rounded-xl border text-xs font-bold ${prefs.fav_teams.includes(tm.code) ? 'bg-amber-500/20 border-amber-400 text-amber-300' : 'border-slate-700 text-slate-300'}`}>
                          {prefs.fav_teams.includes(tm.code) ? '★ Favourite Team' : '☆ Follow Team'}
                        </button>
                      </div>
                      <h3 className="text-sm font-black mb-2">Squad &amp; Player Stats</h3>
                      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-3">
                        {(tm.squad || []).map((p) => (
                          <div key={p.player_id} onClick={() => { setSelectedPlayerId(p.player_id); setNav('PLAYERS'); }} className={`p-3 rounded-xl border cursor-pointer hover:border-emerald-500 ${subCardCls}`}>
                            <div className="font-bold text-sm">{p.name}</div>
                            <div className="text-[11px] text-emerald-400">{p.role}</div>
                            <div className="mono text-xs text-slate-400 mt-1">Avg {p.avg} • SR {p.sr} {p.econ > 0 ? `• Econ ${p.econ}` : ''}</div>
                          </div>
                        ))}
                      </div>
                    </div>
                  );
                })()}
              </div>
            )}

            {/* ==================== MATCHES ==================== */}
            {nav === 'MATCHES' && (
              <div className="space-y-4">
                <div className="flex flex-wrap items-center justify-between gap-3">
                  <h1 className="text-2xl font-black">🏏 All Cricket Matches</h1>
                  <div className="flex flex-wrap gap-2">
                    {['ALL', 'LIVE', 'UPCOMING', 'COMPLETED'].map((st) => (
                      <button key={st} onClick={() => setMatchStatusFilter(st)} className={`px-3 py-1.5 rounded-xl text-xs font-bold ${matchStatusFilter === st ? 'bg-emerald-500 text-slate-950' : 'bg-slate-800 text-slate-300'}`}>{st}</button>
                    ))}
                    {['ALL', 'INTL', 'IPL'].map((lg) => (
                      <button key={lg} onClick={() => setMatchLeagueFilter(lg)} className={`px-3 py-1.5 rounded-xl text-xs font-bold ${matchLeagueFilter === lg ? 'bg-sky-500 text-slate-950' : 'bg-slate-800 text-slate-300'}`}>{lg === 'INTL' ? 'World Cup / INTL' : lg}</button>
                    ))}
                  </div>
                </div>
                <div className="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-3 gap-4">
                  {allMatches
                    .filter((m) => matchStatusFilter === 'ALL' || m.status === matchStatusFilter)
                    .filter((m) => matchLeagueFilter === 'ALL' || m.league === matchLeagueFilter)
                    .map((m) => (
                      <MatchScoreCard
                        key={m.match_id}
                        m={m}
                        isActive={activeMatch?.match_id === m.match_id}
                        isSaved={prefs.saved_matches.includes(m.match_id)}
                        onToggleSave={(id) => toggleArrayPref('saved_matches', id)}
                        onClick={() => { setActiveMatchId(m.match_id); setNav('LIVE'); }}
                        isDark={isDark}
                      />
                    ))}
                </div>
              </div>
            )}

            {/* ==================== VIDEOS ==================== */}
            {nav === 'VIDEOS' && (
              <div className="space-y-5">
                <div className="flex flex-wrap items-center justify-between gap-3">
                  <div>
                    <h1 className="text-2xl font-black">🎬 Match Highlights &amp; Official Video Library</h1>
                    <p className={`text-xs ${mutedCls}`}>Authorized long-form highlights from ICC, Cricket Australia, ECB, Mumbai Indians, CSK + JioHotstar / IPLT20 / ICC.tv / FanCode</p>
                  </div>
                  <div className="flex gap-2">
                    <input
                      type="text"
                      value={videoSearch}
                      onChange={(e) => setVideoSearch(e.target.value)}
                      placeholder="Search match or team..."
                      className={`rounded-xl border px-3 py-1.5 text-xs ${isDark ? 'bg-slate-900 border-slate-700 text-white' : 'bg-white border-slate-300 text-slate-900'}`}
                    />
                    <button onClick={() => refreshVideos(videoCategory, videoSearch)} className="px-3.5 py-1.5 rounded-xl bg-emerald-500 text-slate-950 font-bold text-xs">Search</button>
                  </div>
                </div>

                {/* Separate Dedicated JioHotstar Direct Access Cards */}
                <div className="grid grid-cols-1 md:grid-cols-3 gap-3">
                  <a
                    href="https://www.hotstar.com/in/sports/cricket"
                    target="_blank"
                    rel="noreferrer"
                    className={`rounded-2xl border p-4 hover:border-sky-400 transition flex items-center justify-between gap-3 ${cardCls}`}
                  >
                    <div>
                      <div className="text-[11px] font-extrabold uppercase text-sky-400">JioHotstar Live TV</div>
                      <div className="font-black text-sm mt-0.5">📺 JioHotstar Live Cricket Videos</div>
                      <div className={`text-xs mt-0.5 ${mutedCls}`}>Open official live cricket streams &amp; match feeds</div>
                    </div>
                    <span className="px-3 py-1.5 rounded-xl bg-sky-500 text-slate-950 font-black text-xs shrink-0">Open ↗</span>
                  </a>
                  <a
                    href="https://www.hotstar.com/in/sports/cricket/highlights"
                    target="_blank"
                    rel="noreferrer"
                    className={`rounded-2xl border p-4 hover:border-amber-400 transition flex items-center justify-between gap-3 ${cardCls}`}
                  >
                    <div>
                      <div className="text-[11px] font-extrabold uppercase text-amber-400">JioHotstar Highlights</div>
                      <div className="font-black text-sm mt-0.5">🎞️ JioHotstar Cricket Highlights</div>
                      <div className={`text-xs mt-0.5 ${mutedCls}`}>Watch full-match highlights, super overs &amp; replays</div>
                    </div>
                    <span className="px-3 py-1.5 rounded-xl bg-amber-400 text-slate-950 font-black text-xs shrink-0">Watch ↗</span>
                  </a>
                  <a
                    href="https://www.hotstar.com/in/sports/cricket/tata-ipl/1260168670"
                    target="_blank"
                    rel="noreferrer"
                    className={`rounded-2xl border p-4 hover:border-emerald-400 transition flex items-center justify-between gap-3 ${cardCls}`}
                  >
                    <div>
                      <div className="text-[11px] font-extrabold uppercase text-emerald-400">JioHotstar TATA IPL</div>
                      <div className="font-black text-sm mt-0.5">⚡ JioHotstar IPL Videos &amp; Replays</div>
                      <div className={`text-xs mt-0.5 ${mutedCls}`}>Dedicated TATA IPL match highlights &amp; videos</div>
                    </div>
                    <span className="px-3 py-1.5 rounded-xl bg-emerald-500 text-slate-950 font-black text-xs shrink-0">IPL ↗</span>
                  </a>
                </div>

                <div className="flex flex-wrap gap-1.5">
                  {(data.video_categories || []).map((cat) => (
                    <button
                      key={cat}
                      onClick={() => { setVideoCategory(cat); refreshVideos(cat, videoSearch); }}
                      className={`px-3 py-1.5 rounded-xl text-xs font-bold ${videoCategory === cat ? 'bg-emerald-500 text-slate-950' : 'bg-slate-800 text-slate-300'}`}
                    >
                      {cat}
                    </button>
                  ))}
                </div>

                <div className="grid grid-cols-1 lg:grid-cols-12 gap-5">
                  <div className="lg:col-span-7">
                    <VideoPlayer
                      url={playerUrl}
                      title={playerTitle}
                      broadcasters={broadcasters}
                      isDark={isDark}
                      onCustomPlay={(u) => { setCustomStreamLock(true); setPlayerUrl(u); setPlayerTitle('Custom Highlight / Stream'); }}
                    />
                  </div>
                  <div className={`lg:col-span-5 rounded-2xl border p-4 ${cardCls}`}>
                    <h3 className="font-black text-sm mb-3">Official Highlight Portals</h3>
                    <div className="space-y-2.5">
                      {broadcasters.map((b) => (
                        <a key={b.name} href={b.url} target="_blank" rel="noreferrer" className={`block p-3 rounded-xl border hover:border-emerald-500 ${subCardCls}`}>
                          <div className="font-extrabold text-xs text-emerald-400">{b.name} ↗</div>
                          <div className="text-[11px] text-slate-400 mt-0.5">{b.note}</div>
                        </a>
                      ))}
                    </div>
                  </div>
                </div>

                <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
                  {videos.map((v) => (
                    <div
                      key={v.video_id}
                      onClick={() => { setCustomStreamLock(true); setPlayerUrl(v.url); setPlayerTitle(`${v.title} — ${v.channel_name}`); }}
                      className={`rounded-2xl border overflow-hidden cursor-pointer hover:border-emerald-500 transition ${cardCls}`}
                    >
                      <div className="relative">
                        <img src={v.thumbnail_url} alt={v.title} className="w-full h-36 object-cover" />
                        <span className="absolute bottom-2 right-2 px-2 py-0.5 rounded bg-black/80 text-white text-[10px] mono font-bold">{v.duration}</span>
                      </div>
                      <div className="p-3">
                        <div className="text-[10px] font-bold text-emerald-400">{v.category} • {v.channel_name}</div>
                        <div className="text-xs font-bold line-clamp-2 mt-1">{v.title}</div>
                      </div>
                    </div>
                  ))}
                </div>
              </div>
            )}

            {/* ==================== NEWS ==================== */}
            {nav === 'NEWS' && (
              <div className="space-y-5">
                <div className="flex flex-wrap items-center justify-between gap-3">
                  <div>
                    <h1 className="text-2xl font-black">📰 CRICKETVERSE News Desk</h1>
                    <p className={`text-xs ${mutedCls}`}>Breaking updates, IPL transfers, World Cup reports, injury bulletins &amp; tactical previews</p>
                  </div>
                  <div className="flex flex-wrap gap-1.5">
                    {(data.news_categories || []).map((cat) => (
                      <button key={cat} onClick={() => { setNewsCategory(cat); refreshNews(cat); }} className={`px-3 py-1.5 rounded-xl text-xs font-bold ${newsCategory === cat ? 'bg-emerald-500 text-slate-950' : 'bg-slate-800 text-slate-300'}`}>{cat}</button>
                    ))}
                  </div>
                </div>
                <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
                  {newsItems.map((n) => (
                    <div key={n.id} className={`rounded-2xl border p-4 flex flex-col justify-between ${cardCls}`}>
                      <div>
                        <div className="flex items-center justify-between gap-2 mb-2">
                          <span className="px-2 py-0.5 rounded-full text-[10px] font-bold bg-emerald-500/15 text-emerald-400 border border-emerald-500/30">{n.category}</span>
                          <span className="text-[11px] text-slate-400">{n.published}</span>
                        </div>
                        <h3 className="font-black text-sm leading-snug">{n.title}</h3>
                        <p className={`text-xs mt-2 ${mutedCls}`}>{n.summary}</p>
                      </div>
                      <div className="mt-3 pt-2 border-t border-slate-800/60 flex justify-between items-center text-[11px]">
                        <span className="font-semibold text-slate-400">{n.source}</span>
                        {n.url && <a href={n.url} target="_blank" rel="noreferrer" className="text-emerald-400 font-bold">Read Full ↗</a>}
                      </div>
                    </div>
                  ))}
                </div>
              </div>
            )}

            {/* ==================== PLAYERS ==================== */}
            {nav === 'PLAYERS' && (
              <div className="space-y-5">
                <div className="flex flex-wrap items-center justify-between gap-3">
                  <h1 className="text-2xl font-black">🌟 Player Profiles, Career Stats &amp; Comparison</h1>
                  <input
                    type="text"
                    value={playerSearch}
                    onChange={(e) => setPlayerSearch(e.target.value)}
                    placeholder="Filter players by name or team..."
                    className={`rounded-xl border px-3 py-1.5 text-xs w-64 ${isDark ? 'bg-slate-900 border-slate-700 text-white' : 'bg-white border-slate-300 text-slate-900'}`}
                  />
                </div>

                <div className="grid grid-cols-1 lg:grid-cols-12 gap-5">
                  {/* Directory */}
                  <div className={`lg:col-span-4 rounded-2xl border p-3 max-h-[680px] overflow-y-auto space-y-1.5 ${cardCls}`}>
                    {playersList
                      .filter((p) => !playerSearch.trim() || `${p.name} ${p.team} ${p.role}`.toLowerCase().includes(playerSearch.toLowerCase()))
                      .map((p) => (
                        <button
                          key={p.player_id}
                          onClick={() => setSelectedPlayerId(p.player_id)}
                          className={`w-full text-left p-2.5 rounded-xl border flex items-center justify-between transition ${selectedPlayer?.player_id === p.player_id ? 'border-emerald-500 bg-emerald-500/15' : subCardCls}`}
                        >
                          <div className="flex items-center gap-2.5">
                            <TeamCrest code={p.team} color={p.team_color} size={30} />
                            <div>
                              <div className="text-xs font-bold">{p.name}</div>
                              <div className="text-[10px] text-slate-400">{p.team_name} • {p.role}</div>
                            </div>
                          </div>
                          <span className="mono text-xs font-bold text-emerald-400">SR {p.strike_rate}</span>
                        </button>
                      ))}
                  </div>

                  {/* Selected Player Profile & Comparison */}
                  {selectedPlayer && (
                    <div className="lg:col-span-8 space-y-4">
                      <div className={`rounded-3xl border p-5 ${cardCls}`}>
                        <div className="flex flex-wrap items-center justify-between gap-3">
                          <div className="flex items-center gap-3.5">
                            <div
                              style={{ background: `linear-gradient(135deg, ${selectedPlayer.team_color}, #0F172A)` }}
                              className="w-16 h-16 rounded-2xl flex items-center justify-center font-black text-xl text-white shadow-lg"
                            >
                              {selectedPlayer.name.split(' ').map((w) => w[0]).join('').slice(0, 2)}
                            </div>
                            <div>
                              <h2 className="text-xl font-black">{selectedPlayer.name}</h2>
                              <div className="text-xs text-emerald-400 font-bold">{selectedPlayer.team_name} ({selectedPlayer.team}) • {selectedPlayer.role}</div>
                              <div className={`text-xs mt-0.5 ${mutedCls}`}>Batting: {selectedPlayer.batting_style} • Bowling: {selectedPlayer.bowling_style}</div>
                            </div>
                          </div>
                          <button
                            onClick={() => toggleArrayPref('fav_players', selectedPlayer.name)}
                            className={`px-3.5 py-1.5 rounded-xl border text-xs font-bold ${prefs.fav_players.includes(selectedPlayer.name) ? 'bg-amber-500/20 border-amber-400 text-amber-300' : 'border-slate-700 text-slate-300'}`}
                          >
                            {prefs.fav_players.includes(selectedPlayer.name) ? '★ Favourite Player' : '☆ Follow Player'}
                          </button>
                        </div>

                        <div className="mt-4 overflow-x-auto">
                          <div className="text-xs font-extrabold uppercase text-slate-400 mb-2">Career Statistics (Test • ODI • T20I • IPL)</div>
                          <table className="w-full text-xs">
                            <thead>
                              <tr className="text-slate-400 border-b border-slate-800">
                                <th className="text-left py-2">Format</th>
                                <th className="text-right py-2">Mat</th>
                                <th className="text-right py-2">Runs</th>
                                <th className="text-right py-2">Avg</th>
                                <th className="text-right py-2">SR</th>
                                <th className="text-right py-2">HS</th>
                                <th className="text-right py-2">100s/50s</th>
                                <th className="text-right py-2">Wkts</th>
                                <th className="text-right py-2">Econ</th>
                              </tr>
                            </thead>
                            <tbody>
                              {(selectedPlayer.formats || []).map((f) => (
                                <tr key={f.format} className="border-b border-slate-800/50">
                                  <td className="py-2 font-black text-emerald-400">{f.format}</td>
                                  <td className="text-right mono">{f.matches}</td>
                                  <td className="text-right mono font-bold">{f.runs}</td>
                                  <td className="text-right mono">{f.average}</td>
                                  <td className="text-right mono">{f.strike_rate}</td>
                                  <td className="text-right mono">{f.highest}</td>
                                  <td className="text-right mono">{f.hundreds}/{f.fifties}</td>
                                  <td className="text-right mono text-red-400 font-bold">{f.wickets}</td>
                                  <td className="text-right mono">{f.economy || '—'}</td>
                                </tr>
                              ))}
                            </tbody>
                          </table>
                        </div>

                        <div className="mt-4 flex flex-wrap gap-2">
                          {(selectedPlayer.records || []).map((rec) => (
                            <span key={rec} className="px-3 py-1 rounded-xl bg-emerald-500/10 border border-emerald-500/30 text-[11px] font-semibold text-emerald-300">{rec}</span>
                          ))}
                        </div>
                      </div>

                      {/* Side-by-Side Comparison */}
                      <div className={`rounded-2xl border p-4 ${cardCls}`}>
                        <div className="flex flex-wrap items-center justify-between gap-2 mb-3">
                          <h3 className="font-black text-sm">⚔️ Player Comparison</h3>
                          <select
                            value={comparePlayerId}
                            onChange={(e) => setComparePlayerId(e.target.value)}
                            className={`rounded-xl border px-3 py-1.5 text-xs ${isDark ? 'bg-slate-900 border-slate-700 text-white' : 'bg-white border-slate-300 text-slate-900'}`}
                          >
                            {playersList.map((p) => <option key={p.player_id} value={p.player_id}>{p.name} ({p.team})</option>)}
                          </select>
                        </div>
                        {comparePlayer && (
                          <div className="grid grid-cols-3 gap-2 text-xs text-center">
                            <div className="font-black text-emerald-500">{selectedPlayer.name}</div>
                            <div className="text-slate-400 font-bold">Metric</div>
                            <div className="font-black text-sky-500">{comparePlayer.name}</div>

                            <div className={`mono font-bold py-1.5 rounded-lg ${isDark ? 'bg-slate-900/50 text-white' : 'bg-slate-100 text-slate-900'}`}>{selectedPlayer.bat_avg}</div>
                            <div className="py-1.5 text-slate-400">Batting Avg</div>
                            <div className={`mono font-bold py-1.5 rounded-lg ${isDark ? 'bg-slate-900/50 text-white' : 'bg-slate-100 text-slate-900'}`}>{comparePlayer.bat_avg}</div>

                            <div className={`mono font-bold py-1.5 rounded-lg ${isDark ? 'bg-slate-900/50 text-white' : 'bg-slate-100 text-slate-900'}`}>{selectedPlayer.strike_rate}</div>
                            <div className="py-1.5 text-slate-400">Strike Rate</div>
                            <div className={`mono font-bold py-1.5 rounded-lg ${isDark ? 'bg-slate-900/50 text-white' : 'bg-slate-100 text-slate-900'}`}>{comparePlayer.strike_rate}</div>

                            <div className={`mono font-bold py-1.5 rounded-lg ${isDark ? 'bg-slate-900/50 text-white' : 'bg-slate-100 text-slate-900'}`}>{selectedPlayer.boundary_pct}%</div>
                            <div className="py-1.5 text-slate-400">Boundary %</div>
                            <div className={`mono font-bold py-1.5 rounded-lg ${isDark ? 'bg-slate-900/50 text-white' : 'bg-slate-100 text-slate-900'}`}>{comparePlayer.boundary_pct}%</div>

                            <div className={`mono font-bold py-1.5 rounded-lg ${isDark ? 'bg-slate-900/50 text-white' : 'bg-slate-100 text-slate-900'}`}>{selectedPlayer.bowl_econ || '—'}</div>
                            <div className="py-1.5 text-slate-400">Bowling Econ</div>
                            <div className={`mono font-bold py-1.5 rounded-lg ${isDark ? 'bg-slate-900/50 text-white' : 'bg-slate-100 text-slate-900'}`}>{comparePlayer.bowl_econ || '—'}</div>
                          </div>
                        )}
                      </div>
                    </div>
                  )}
                </div>
              </div>
            )}

          </main>
        </div>
      );
    }

    ReactDOM.createRoot(document.getElementById('root')).render(<App />);
  </script>
  <noscript>
    <main style="padding:2rem;font-family:sans-serif;max-width:900px;margin:auto;">
      <h1>CRICKETVERSE — Live Cricket Scores, World Cup &amp; IPL</h1>
      <p>Follow live ball-by-ball cricket commentary, live broadcasts, IPL &amp; ICC World Cup points tables, match highlights, cricket news, and player statistics.</p>
    </main>
  </noscript>
</body>
</html>"""
    return html_doc.replace("__SEO_HEAD__", seo_head)
