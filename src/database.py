"""
Database Layer
--------------
Handles persistence of decisions and retrieval of history
"""

import mysql.connector
import json
from typing import Dict, List


# -----------------------------
# Database Connection
# -----------------------------

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="YOUR_PASSWORD",
        database="decision_companion"
    )


# -----------------------------
# Save Decision
# -----------------------------

def save_decision(
    decision_type: str,
    explanation_obj: Dict,
    options: List[Dict],
    weights: Dict[str, float]
):
    conn = get_connection()
    cursor = conn.cursor()

    # Insert decision
    decision_query = """
        INSERT INTO decisions
        (decision_type, winner_option, winner_score, confidence, confidence_label, explanation)
        VALUES (%s, %s, %s, %s, %s, %s)
    """

    cursor.execute(
        decision_query,
        (
            decision_type,
            explanation_obj["winner"],
            explanation_obj["winner_score"],
            explanation_obj["confidence"],
            explanation_obj["confidence_label"],
            explanation_obj["summary"]
        )
    )

    decision_id = cursor.lastrowid

    # Insert options
    option_query = """
        INSERT INTO decision_options (decision_id, option_name, option_payload)
        VALUES (%s, %s, %s)
    """

    for option in options:
        cursor.execute(
            option_query,
            (
                decision_id,
                option["name"],
                json.dumps(option)
            )
        )

    # Insert weights
    weight_query = """
        INSERT INTO decision_weights (decision_id, feature_name, weight_value)
        VALUES (%s, %s, %s)
    """

    for feature, weight in weights.items():
        cursor.execute(
            weight_query,
            (
                decision_id,
                feature,
                weight
            )
        )

    conn.commit()
    cursor.close()
    conn.close()


# -----------------------------
# Fetch Recent Decisions
# -----------------------------

def fetch_recent_decisions(limit: int = 5):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
        SELECT id, decision_type, winner_option, confidence_label, created_at
        FROM decisions
        ORDER BY created_at DESC
        LIMIT %s
    """

    cursor.execute(query, (limit,))
    results = cursor.fetchall()

    cursor.close()
    conn.close()
    return results
