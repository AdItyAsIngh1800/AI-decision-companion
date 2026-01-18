"""
Explainability Engine
---------------------
Generates human-readable explanations for recommendations
"""

from typing import Dict, List, Tuple


# --------------------------------
# 1. Identify Key Contributors
# --------------------------------

def top_contributors(
    contributions: Dict[str, float],
    top_k: int = 2
) -> List[Tuple[str, float]]:
    """
    Returns top contributing features
    """
    return sorted(
        contributions.items(),
        key=lambda x: x[1],
        reverse=True
    )[:top_k]


# --------------------------------
# 2. Identify Weak / Trade-off Areas
# --------------------------------

def weakest_features(
    contributions: Dict[str, float],
    weights: Dict[str, float],
    bottom_k: int = 1
) -> List[str]:
    """
    Weak features = high weight but low contribution
    """
    weakness_score = {}

    for feature, weight in weights.items():
        weakness_score[feature] = weight - contributions.get(feature, 0)

    return sorted(
        weakness_score,
        key=lambda x: weakness_score[x],
        reverse=True
    )[:bottom_k]


# --------------------------------
# 3. Confidence Score
# --------------------------------

def confidence_score(
    sorted_scores: List[Tuple[str, float]]
) -> float:
    """
    Measures how decisive the top option is
    """
    if len(sorted_scores) < 2:
        return 1.0

    top_score = sorted_scores[0][1]
    second_score = sorted_scores[1][1]

    if top_score == 0:
        return 0.0

    return round((top_score - second_score) / top_score, 3)


# --------------------------------
# 4. Generate Explanation Text
# --------------------------------

def generate_explanation(
    ranking: List[Tuple[str, float]],
    contributions: Dict[str, Dict[str, float]],
    weights: Dict[str, float]
) -> Dict[str, object]:
    """
    Generates full explanation for the winning option
    """

    winner, winner_score = ranking[0]
    runner_up = ranking[1][0] if len(ranking) > 1 else None

    winner_contrib = contributions[winner]

    # Top reasons
    top_features = top_contributors(winner_contrib)
    top_reason_text = ", ".join(
        [f"{f} ({round(c*100)}%)" for f, c in top_features]
    )

    # Trade-offs
    weak_features = weakest_features(winner_contrib, weights)
    tradeoff_text = ", ".join(weak_features)

    # Confidence
    confidence = confidence_score(ranking)

    if confidence > 0.15:
        confidence_label = "High"
    elif confidence > 0.07:
        confidence_label = "Medium"
    else:
        confidence_label = "Low"

    explanation = {
        "winner": winner,
        "winner_score": round(winner_score, 3),
        "top_reasons": top_features,
        "tradeoffs": weak_features,
        "confidence": confidence,
        "confidence_label": confidence_label,
        "summary": (
            f"{winner} was selected because it performs strongly in "
            f"{top_reason_text}, which aligns closely with your priorities. "
            f"The main trade-off is in {tradeoff_text}. "
            f"Decision confidence is {confidence_label}."
        )
    }

    if runner_up:
        explanation["runner_up"] = runner_up

    return explanation