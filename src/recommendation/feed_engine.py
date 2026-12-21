"""Hybrid Personalized Sports Feed Recommender.

Combines:
1. Content-based TF-IDF cosine similarity between user preference profile (favorite teams,
   players, categories, and liked items) and feed items.
2. Explicit entity affinity boosts (favorite teams/players + followed live match teams).
3. Implicit interaction feedback (liked / bookmarked / muted items).
4. Freshness decay & baseline popularity.
Returns transparent score breakdowns so users can see *why* each item was recommended.
"""

from dataclasses import dataclass
from typing import Dict, List, Set
import math
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from src.data.cricket_data import FEED_ITEMS, TEAMS, FeedItem


@dataclass
class UserProfile:
    favorite_teams: List[str]
    favorite_players: List[str]
    preferred_categories: List[str]
    liked_ids: Set[str]
    bookmarked_ids: Set[str]
    muted_ids: Set[str]


@dataclass
class RecommendedFeedItem:
    item: FeedItem
    match_score: float  # 0..100
    reasons: List[str]
    score_breakdown: Dict[str, float]


def _item_document(item: FeedItem) -> str:
    team_names = [TEAMS[t].name for t in item.teams if t in TEAMS]
    parts = [
        item.title,
        item.category,
        " ".join(item.teams),
        " ".join(team_names),
        " ".join(item.players),
        " ".join(item.tags),
        item.summary,
    ]
    return " ".join(parts)


def rank_feed_items(
    user: UserProfile,
    active_match_teams: List[str] | None = None,
    items: List[FeedItem] | None = None,
) -> List[RecommendedFeedItem]:
    """Rank feed items using a hybrid content + collaborative/interaction scoring model."""
    catalog = [it for it in (items or FEED_ITEMS) if it.item_id not in user.muted_ids]
    if not catalog:
        return []

    docs = [_item_document(it) for it in catalog]

    # Build user query document from explicit interests + liked item history
    user_tokens: List[str] = []
    for t in user.favorite_teams:
        user_tokens.append(t)
        if t in TEAMS:
            user_tokens.append(TEAMS[t].name)
    user_tokens.extend(user.favorite_players)
    user_tokens.extend(user.preferred_categories)
    if active_match_teams:
        user_tokens.extend(active_match_teams)

    liked_items = [it for it in (items or FEED_ITEMS) if it.item_id in user.liked_ids]
    for li in liked_items:
        user_tokens.append(_item_document(li))

    user_query = " ".join(user_tokens).strip() or "cricket tactics live win probability"

    vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
    matrix = vectorizer.fit_transform(docs + [user_query])
    item_vecs = matrix[:-1]
    user_vec = matrix[-1]
    sims = cosine_similarity(item_vecs, user_vec).flatten()

    ranked: List[RecommendedFeedItem] = []
    for idx, item in enumerate(catalog):
        content_sim = float(sims[idx])  # 0..1

        # Explicit entity matching
        team_overlap = [t for t in item.teams if t in user.favorite_teams]
        player_overlap = [p for p in item.players if p in user.favorite_players]
        cat_match = 1.0 if item.category in user.preferred_categories else 0.0
        live_context_match = 1.0 if active_match_teams and any(t in active_match_teams for t in item.teams) else 0.0

        entity_score = min(1.0, 0.35 * len(team_overlap) + 0.45 * len(player_overlap) + 0.25 * cat_match + 0.15 * live_context_match)
        recency_score = math.exp(-item.published_mins_ago / 140.0)
        pop_score = item.base_popularity
        liked_boost = 0.08 if item.item_id in user.bookmarked_ids else 0.0

        # Weighted hybrid score
        raw_score = (
            0.36 * min(1.0, content_sim * 2.2)
            + 0.36 * entity_score
            + 0.16 * recency_score
            + 0.12 * pop_score
            + liked_boost
        )
        pct_score = round(max(12.0, min(99.0, raw_score * 100.0)), 1)

        reasons: List[str] = []
        if team_overlap:
            reasons.append(f"Follows {', '.join(team_overlap)}")
        if player_overlap:
            reasons.append(f"Features {', '.join(player_overlap[:2])}")
        if cat_match:
            reasons.append(f"Preferred topic: {item.category}")
        if live_context_match and not team_overlap:
            reasons.append("Relevant to current live match")
        if liked_items and content_sim > 0.12:
            reasons.append("Similar to articles you liked")
        if not reasons:
            reasons.append("Trending across T20 analytics")

        ranked.append(
            RecommendedFeedItem(
                item=item,
                match_score=pct_score,
                reasons=reasons,
                score_breakdown={
                    "TF-IDF Similarity": round(min(1.0, content_sim * 2.2) * 36.0, 1),
                    "Profile Affinity": round(entity_score * 36.0, 1),
                    "Freshness": round(recency_score * 16.0, 1),
                    "Trending": round(pop_score * 12.0, 1),
                },
            )
        )

    ranked.sort(key=lambda r: r.match_score, reverse=True)
    return ranked
