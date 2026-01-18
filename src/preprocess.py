"""
Preprocessing Layer
-------------------
Transforms raw decision options into normalized feature vectors (0–1)
"""

from typing import List, Dict
try:
    from textblob import TextBlob
    TEXT_AVAILABLE = True
except:
    TEXT_AVAILABLE = False


# -----------------------------
# 1. Normalize Numeric Features
# -----------------------------

def normalize_numeric_features(
    options: List[Dict],
    feature_direction: Dict[str, str]
) -> Dict[str, Dict[str, float]]:
    """
    Normalizes numeric features to [0,1] scale
    """

    feature_values = {}

    # Collect values for each numeric feature
    for option in options:
        for feature, value in option.get("numeric_features", {}).items():
            feature_values.setdefault(feature, []).append(value)

    # Compute min-max for each feature
    min_max = {
        feature: (min(values), max(values))
        for feature, values in feature_values.items()
    }

    normalized = {}

    for option in options:
        name = option["name"]
        normalized[name] = {}

        for feature, value in option.get("numeric_features", {}).items():
            min_v, max_v = min_max[feature]

            # Edge case: all values same
            if min_v == max_v:
                score = 1.0
            else:
                if feature_direction.get(feature, "max") == "max":
                    score = (value - min_v) / (max_v - min_v)
                else:
                    score = (max_v - value) / (max_v - min_v)

            normalized[name][feature] = round(score, 3)

    return normalized


# --------------------------------
# 2. Encode Categorical Features
# --------------------------------

def encode_categorical_features(
    options: List[Dict],
    category_mappings: Dict[str, Dict[str, float]]
) -> Dict[str, Dict[str, float]]:
    """
    Encodes categorical features using preference mappings
    """

    encoded = {}

    for option in options:
        name = option["name"]
        encoded[name] = {}

        for feature, category in option.get("categorical_features", {}).items():
            mapping = category_mappings.get(feature, {})
            encoded[name][feature] = mapping.get(category, 0.5)  # neutral fallback

    return encoded


# --------------------------------
# 3. Extract Text-Based Features
# --------------------------------

def extract_text_features(
    options: List[Dict]
) -> Dict[str, Dict[str, float]]:
    """
    Extracts sentiment score from text fields (0–1)
    """

    text_scores = {}

    for option in options:
        name = option["name"]
        text_scores[name] = {}

        for field, text in option.get("text_features", {}).items():
            if TEXT_AVAILABLE:
                polarity = TextBlob(text).sentiment.polarity  # -1 to +1
                normalized = (polarity + 1) / 2
            else:
                normalized = 0.5  # fallback if NLP lib not available

            text_scores[name][f"{field}_sentiment"] = round(normalized, 3)

    return text_scores


# --------------------------------
# 4. Merge All Features Together
# --------------------------------

def preprocess_options(
    options: List[Dict],
    feature_direction: Dict[str, str],
    category_mappings: Dict[str, Dict[str, float]]
) -> Dict[str, Dict[str, float]]:
    """
    Master preprocessing function
    """

    numeric = normalize_numeric_features(options, feature_direction)
    categorical = encode_categorical_features(options, category_mappings)
    text = extract_text_features(options)

    processed = {}

    for option in options:
        name = option["name"]
        processed[name] = {}

        processed[name].update(numeric.get(name, {}))
        processed[name].update(categorical.get(name, {}))
        processed[name].update(text.get(name, {}))

    return processed