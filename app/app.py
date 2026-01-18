import streamlit as st
import json
import sys
import os

# Make src importable
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.preprocess import preprocess_options
from src.scoring import compute_scores, rank_options
from src.explain import generate_explanation

# Optional DB
try:
    from src.database import save_decision, fetch_recent_decisions
    DB_AVAILABLE = True
except:
    DB_AVAILABLE = False


# -----------------------------
# App Config
# -----------------------------
st.set_page_config(page_title="AI Decision Companion", layout="wide")
st.title("🧠 AI Decision Companion")
st.caption("Explainable choice recommendation system")

# -----------------------------
# Session State
# -----------------------------
if "options" not in st.session_state:
    st.session_state.options = []

# -----------------------------
# Sidebar — Decision Setup
# -----------------------------
st.sidebar.header("Decision Setup")

decision_type = st.sidebar.selectbox(
    "Decision Type",
    ["Job Offer", "Phone Purchase", "College Selection", "Custom"]
)

load_demo = st.sidebar.button("Load Demo (Job Offers)")

if load_demo:
    with open("data/sample.json") as f:
        demo = json.load(f)
    st.session_state.options = demo["options"]
    st.session_state.weights = demo["weights"]

# -----------------------------
# Main Layout
# -----------------------------
col1, col2 = st.columns([1.2, 1])

# =============================
# LEFT: Option Input
# =============================
with col1:
    st.subheader("1️⃣ Options")

    if st.button("➕ Add Option"):
        st.session_state.options.append({
            "name": f"Option {len(st.session_state.options)+1}",
            "numeric_features": {"salary": 0, "growth": 0, "work_life": 0},
            "categorical_features": {"location": "remote"},
            "text_features": {"notes": ""}
        })

    for idx, option in enumerate(st.session_state.options):
        with st.expander(option["name"], expanded=False):
            option["name"] = st.text_input(
                "Name", option["name"], key=f"name_{idx}"
            )

            st.markdown("**Numeric Features**")
            option["numeric_features"]["salary"] = st.slider(
                "Salary", 0, 100, option["numeric_features"]["salary"], key=f"sal_{idx}"
            )
            option["numeric_features"]["growth"] = st.slider(
                "Growth", 0, 10, option["numeric_features"]["growth"], key=f"gro_{idx}"
            )
            option["numeric_features"]["work_life"] = st.slider(
                "Work-Life", 0, 10, option["numeric_features"]["work_life"], key=f"wl_{idx}"
            )

            st.markdown("**Categorical**")
            option["categorical_features"]["location"] = st.selectbox(
                "Location",
                ["remote", "hybrid", "onsite"],
                index=["remote", "hybrid", "onsite"].index(
                    option["categorical_features"]["location"]
                ),
                key=f"loc_{idx}"
            )

            option["text_features"]["notes"] = st.text_area(
                "Notes", option["text_features"]["notes"], key=f"note_{idx}"
            )

# =============================
# RIGHT: Priorities + Results
# =============================
with col2:
    st.subheader("2️⃣ Priorities")

    weights = {
        "salary": st.slider("Salary Priority (%)", 0, 100, 40),
        "growth": st.slider("Growth Priority (%)", 0, 100, 30),
        "work_life": st.slider("Work-Life Priority (%)", 0, 100, 20),
        "location": st.slider("Location Priority (%)", 0, 100, 10)
    }

    total_weight = sum(weights.values())
    if total_weight != 100:
        st.warning(f"Total = {total_weight}%. We will auto-normalize.")

    st.divider()

    if st.button("🚀 Recommend Best Option", type="primary"):
        if len(st.session_state.options) < 1:
            st.error("Please add at least one option.")
        else:
            FEATURE_DIRECTION = {
                "salary": "max",
                "growth": "max",
                "work_life": "max"
            }

            CATEGORY_MAPPING = {
                "location": {
                    "remote": 1.0,
                    "hybrid": 0.7,
                    "onsite": 0.3
                }
            }

            # Step 2
            processed = preprocess_options(
                st.session_state.options,
                FEATURE_DIRECTION,
                CATEGORY_MAPPING
            )

            # Step 3
            scores, contributions = compute_scores(processed, weights)
            ranking = rank_options(scores)

            # Step 4
            explanation = generate_explanation(
                ranking=ranking,
                contributions=contributions,
                weights=weights
            )

            # -----------------------------
            # OUTPUT
            # -----------------------------
            st.subheader("✅ Recommendation")
            st.success(f"**{explanation['winner']}**")

            st.markdown("### 🧠 Explanation")
            st.write(explanation["summary"])

            st.metric(
                "Decision Confidence",
                explanation["confidence_label"],
                f"{round(explanation['confidence']*100)}%"
            )

            st.markdown("### 📊 Scores")
            st.table(
                [{"Option": k, "Score": v} for k, v in ranking]
            )

            # Save decision
            if DB_AVAILABLE:
                if st.button("💾 Save Decision"):
                    save_decision(
                        decision_type=decision_type,
                        explanation_obj=explanation,
                        options=st.session_state.options,
                        weights=weights
                    )
                    st.success("Decision saved!")

    # -----------------------------
    # History
    # -----------------------------
    if DB_AVAILABLE:
        st.divider()
        st.subheader("🗂️ Recent Decisions")
        history = fetch_recent_decisions()
        if history:
            st.table(history)
        else:
            st.caption("No decisions saved yet.")