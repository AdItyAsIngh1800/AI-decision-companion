# 🧠 AI Decision Companion
### Explainable Choice Recommendation System

AI Decision Companion is an explainable decision-support system that helps users
choose the best option among multiple alternatives by combining weighted priorities,
transparent scoring, and human-readable explanations.

Unlike traditional recommendation systems that only rank options, this system
clearly explains *why* a choice wins and what trade-offs the user is making.

---

## 🚀 Features

- Accepts multiple decision options (jobs, phones, colleges, etc.)
- User-defined priorities via weighted sliders
- Normalized and fair comparison across heterogeneous features
- Transparent scoring with per-feature contribution tracking
- Explainable recommendations with trade-off analysis
- Decision confidence estimation
- Optional persistence using SQL (MySQL / SQLite)
- Interactive Streamlit UI

---

## 🧠 How It Works (High-Level)

1. **Input Layer**
   - User enters multiple options
   - Defines priorities (weights) for decision criteria

2. **Preprocessing Layer**
   - Normalizes numeric features (min-max)
   - Encodes categorical preferences
   - Extracts optional sentiment from text inputs

3. **Scoring Engine**
   - Computes weighted decision scores
   - Tracks per-feature contributions

4. **Explainability Engine**
   - Identifies top reasons for recommendation
   - Highlights trade-offs
   - Estimates confidence of the decision

5. **Storage Layer (Optional)**
   - Stores decisions, options, and weights in SQL
   - Enables decision history tracking

6. **UI Layer**
   - Interactive Streamlit interface
   - Clear presentation of results and explanations

---

## 📐 Architecture Overview
User Input (UI)

↓

Preprocessing (Normalization, Encoding, NLP)

↓

Scoring Engine (Weighted Decision Matrix)

↓

Explainability Engine (Why, Trade-offs, Confidence)

↓

Recommendation Output + Optional SQL Storage

---

## 🛠️ Tech Stack

- **Python**
- **Streamlit** (UI)
- **NumPy / Pandas** (data handling)
- **TextBlob** (optional NLP)
- **MySQL / SQLite** (persistence)

---

## ▶️ How to Run
```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # Mac/Linux
# venv\Scripts\activate   # Windows

# Install dependencies
pip install -r requirements.txt

# Run app
streamlit run app/app.py

```
----------

## **📊 Example Output**

  

**Recommendation:** Option A

**Explanation:**

Option A was selected because it performs strongly in salary and growth,

which together align with the majority of the user’s priorities.

The main trade-off is moderate work-life balance.

Decision confidence is High.

----------

## **🔮 Future Improvements**

-   Counterfactual analysis (“If salary mattered less…”)
    
-   Transformer-based text embeddings
    
-   User preference learning over time
    
-   Visualization heatmaps for comparison
    

----------

## **👤 Author**
ADITYA SINGH

Built as a capstone project demonstrating applied ML, explainable AI,

and product-oriented system design.