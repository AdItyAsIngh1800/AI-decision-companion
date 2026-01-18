"""
Scoring Engine
--------------
Computes weighted scores and feature contributions
"""

from typing import Dict, Tuple


# --------------------------------
# 1. Normalize Weights
# --------------------------------

def normalize_weights(weights: Dict[str, float]) -> Dict[str, float]:
    """
    Ensures weights sum to 1
    Handles zero or invalid weights safely
    """

    total = sum(weights.values())

    # Edge case: all weights zero
    if total == 0:
        equal_weight = 1 / len(weights)
        return {k: equal_weight for k in weights}

    return {k: round(v / total, 3) for k, v in weights.items()}


# --------------------------------
# 2. Compute Scores & Contributions
# --------------------------------

def compute_scores(
    processed_features: Dict[str, Dict[str, float]],
    weights: Dict[str, float]
) -> Tuple[Dict[str, float], Dict[str, Dict[str, float]]]:
    """
    Computes final score and per-feature contribution
    """

    normalized_weights = normalize_weights(weights)

    scores = {}
    contributions = {}

    for option, features in processed_features.items():
        total_score = 0.0
        contributions[option] = {}

        for feature, weight in normalized_weights.items():
            feature_value = features.get(feature, 0.0)
            contrib = weight * feature_value

            contributions[option][feature] = round(contrib, 4)
            total_score += contrib

        scores[option] = round(total_score, 4)

    return scores, contributions


# --------------------------------
# 3. Rank Options
# --------------------------------

def rank_options(scores: Dict[str, float]):
    """
    Returns options sorted by score (descending)
    """

    return sorted(scores.items(), key=lambda x: x[1], reverse=True)