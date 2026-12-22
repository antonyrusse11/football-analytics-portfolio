# Football Analytics Portfolio

Applied football data analytics projects built in Python using **StatsBomb Open Data**—moving from match-level tactical visuals and squad profiling to calibrated Expected Goals (xG) modeling and a live, interactive web application.

🚀 **Live App:** [Interactive xG Explorer (Streamlit)](https://koln-xg-explorer.streamlit.app/)

---

## Projects

### 1. Match Shot Map — Bayer Leverkusen vs. 1. FC Köln (Bundesliga 2023/24)
* **Files:** `leverkusen_vs_koln_shotmap.ipynb` · `leverkusen_vs_koln_shotmap.png`
* **Focus:** Shot locations, outcomes, and xG sizing comparing both sides on a dark-mode `mplsoccer` pitch.

![Leverkusen vs Köln Shot Map](leverkusen_vs_koln_shotmap.png)

### 2. Squad Passing Profile — Bayer Leverkusen (Bundesliga 2023/24)
* **Files:** `leverkusen_squad_passing_profile.ipynb` · `leverkusen_squad_passing_profile.png`
* **Focus:** Season-level passing volume, progression, and squad comparison metrics.
* **Limitation:** Minutes played are estimated from event data rather than official match-sheet substitution timestamps.

![Leverkusen Squad Passing Profile](leverkusen_squad_passing_profile.png)

### 3. Expected Goals (xG) Modeling & Calibration
* **Files:** `xg_model_statsbomb.ipynb` · `xg_calibration_curve.png` · `xg_logreg_model.pkl`
* **Data:** Non-penalty shots across Bundesliga 2023/24, World Cup 2022, and La Liga 2020/21 (`statsbombpy`).
* **Features:** Shot distance, goal-mouth angle (`atan2`), header flag, first-time flag, and defensive pressure flag.
* **Result:** Evaluated on a stratified 25% holdout set against StatsBomb's xG benchmark using **ROC-AUC**, **LogLoss**, and **Brier Score**. An interpretable **Logistic Regression** baseline outperformed `HistGradientBoostingClassifier` across all three metrics and was serialized via `joblib` for deployment.
* **Limitation:** Event-level features only—freeze-frame defender and goalkeeper coordinates are excluded, so heavily blocked shots or open-goal tap-ins aren't adjusted for keeper positioning.

![xG Calibration Curve](xg_calibration_curve.png)

### 4. Interactive xG Explorer (Live Web App)
* **Live URL:** [https://koln-xg-explorer.streamlit.app/](https://koln-xg-explorer.streamlit.app/)
* **Files:** `app.py` · `requirements.txt` · `xg_logreg_model.pkl`
* **What it does:** Wraps the trained Logistic Regression xG model in a Streamlit interface. Users can drag shot coordinates (`x`, `y`) across a StatsBomb 120×80 half-pitch, toggle shot context (header, first-time, under pressure), and inspect the live predicted xG, shot distance, goal angle, and sightline cone to both posts.

---

## Tech Stack
* **Languages & Data:** Python, `pandas`, `numpy`, `statsbombpy`
* **Modeling:** `scikit-learn`, `joblib`
* **Visualization & Web:** `matplotlib`, `mplsoccer`, Streamlit (Community Cloud)

## Running the App Locally
```bash
git clone [https://github.com/antonyrusse11/football-analytics-portfolio.git](https://github.com/antonyrusse11/football-analytics-portfolio.git)
cd football-analytics-portfolio
pip install -r requirements.txt
streamlit run app.py
