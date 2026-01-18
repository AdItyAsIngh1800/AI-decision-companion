CREATE DATABASE IF NOT EXISTS decision_companion;
USE decision_companion;

-- -----------------------------
-- Main decision table
-- -----------------------------
CREATE TABLE IF NOT EXISTS decisions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    decision_type VARCHAR(50),
    winner_option VARCHAR(100),
    winner_score FLOAT,
    confidence FLOAT,
    confidence_label VARCHAR(20),
    explanation TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- -----------------------------
-- Options considered
-- -----------------------------
CREATE TABLE IF NOT EXISTS decision_options (
    id INT AUTO_INCREMENT PRIMARY KEY,
    decision_id INT,
    option_name VARCHAR(100),
    option_payload JSON,
    FOREIGN KEY (decision_id) REFERENCES decisions(id) ON DELETE CASCADE
);

-- -----------------------------
-- Weights / priorities
-- -----------------------------
CREATE TABLE IF NOT EXISTS decision_weights (
    id INT AUTO_INCREMENT PRIMARY KEY,
    decision_id INT,
    feature_name VARCHAR(50),
    weight_value FLOAT,
    FOREIGN KEY (decision_id) REFERENCES decisions(id) ON DELETE CASCADE
);