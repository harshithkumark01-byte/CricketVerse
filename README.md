# 🏏 CRICKETVERSE — Ultimate Live Cricket Platform

**Live Website:** https://cricketverse-dyy0.onrender.com/

A real-time cricket platform built with **Starlette ASGI**, **WebSockets**, **React 18**, **Tailwind CSS**, **CricAPI / Sportmonks**, and **scikit-learn** — featuring live ball-by-ball scoreboards, live video streams, official JioHotstar / ICC.tv / FanCode portals, World Cup & IPL hubs, match highlights, news, player stats, and owner sign-up notifications.

## Core Features

| Feature | Implementation |
|---|---|
| **Live Match Engine & API** | Built-in ball-by-ball T20 simulator (International + all 10 IPL franchises) plus live external data sync for **CricAPI (CricketData.org)** and **Sportmonks Cricket API v2** with scorecard enrichment and timeline tracking. |
| **Live Video & Highlights** | In-app YouTube/MP4/HLS (`.m3u8`) video player, live official cricket highlights feeds (IPL & International YouTube RSS), official broadcaster links, and live match key-moment replay ticker. |
| **AI Match Analyst** | Live broadcast desk Q&A and tactical briefs grounded in real-time match telemetry. Supports Google Gemini (`GEMINI_API_KEY`) or OpenAI (`OPENAI_API_KEY`) with a built-in context-aware Tactical AI Engine fallback. |
| **Live Win Probability** | DLS-inspired resource curve + calibrated logistic state-space model computing real-time win %, uncertainty bands, Pressure Index, projected score, and statistical factor attributions. |
| **Team Comparison** | Head-to-head metrics, 6-axis normalized radar chart, phase-wise Powerplay/Middle/Death run rates & economies, impact player tables, and automated tactical edge detection. |
| **Personalized Sports Feed** | Hybrid recommender combining TF-IDF cosine similarity, explicit team/player/topic affinity, live match context, freshness decay, and real-time Like/Save/Mute feedback loops. |
| **Performance Prediction** | `scikit-learn` `GradientBoostingRegressor` & `RandomForestRegressor` models predicting batter runs/strike rate and bowler wickets/economy with test-set MAE/R² and feature importance charts. |

## Project Structure

```text
Sports Live/
├── app.py                              # Streamlit dashboard & broadcast UI
├── requirements.txt                    # Python dependencies
├── .env.example                        # Optional LLM / Sports API keys
├── .streamlit/config.toml              # Dark broadcast theme
├── src/
│   ├── api/cricket_api.py              # CricAPI & Sportmonks live cricket feed client
│   ├── data/cricket_data.py            # Teams, players, venues, H2H, feed catalog
│   ├── media/video_highlights.py       # Official cricket highlights RSS & video helpers
│   ├── simulator/live_engine.py        # Ball-by-ball T20 live match engine
│   ├── models/win_probability.py       # Statistical live win probability model
│   ├── models/performance_predictor.py # scikit-learn ML player performance models
│   ├── analytics/team_comparison.py    # Phase & matchup team analytics
│   ├── recommendation/feed_engine.py   # Hybrid TF-IDF + affinity recommender
│   └── ai/match_analyst.py             # LLM + grounded tactical AI engine
└── tests/
    └── test_core.py                    # Automated unit & integration tests
```

## Quick Start

```powershell
cd "d:\project\Sports Live"
.\.venv\Scripts\activate
uvicorn app:asgi_app --host 0.0.0.0 --port 8501
```

## Public Cloud Deployment & Google Search Visibility

1. **Deploy publicly** (e.g. Render Web Service via `render.yaml` or Railway/Fly):
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `uvicorn app:asgi_app --host 0.0.0.0 --port $PORT`
   - **Health Check Path:** `/health`
   - Add environment variables (`CRICKET_API_KEY`, `SPORTMONKS_API_KEY`, `OWNER_EMAIL`, and `GOOGLE_SITE_VERIFICATION` when obtained).
2. **Submit to Google Search Console:**
   - Open Google Search Console (`https://search.google.com/search-console`), add your deployed public URL (e.g. `https://cricketverse.onrender.com`), verify ownership using the `GOOGLE_SITE_VERIFICATION` env var, and submit `https://<your-domain>/sitemap.xml` (`/robots.txt` and `/sitemap.xml` are served automatically).

## Run Tests

```powershell
cd "d:\project\Sports Live"
.\.venv\Scripts\pytest -v
```
