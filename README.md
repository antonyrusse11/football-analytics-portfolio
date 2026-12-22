# football-analytics-portfolio

Bundesliga & football analytics projects using Python, StatsBomb open data, `mplsoccer`, and `scikit-learn`.

---

## Project 1: Match Shot Map & xG — Bayer Leverkusen 3–0 1. FC Köln
**Bundesliga · 8 Oct 2023 (Data: StatsBomb Open Data)** · Notebook: [`leverkusen_vs_koln_shotmap.ipynb`](leverkusen_vs_koln_shotmap.ipynb)

![Bayer Leverkusen 3-0 1. FC Köln Shot Map & xG](leverkusen_vs_koln_shotmap.png)

### Key Takeaways
* **Leverkusen (3 goals | 2.94 xG):** Dominated central box volume, generating the bulk of their chances around the penalty spot and six-yard box.
* **1. FC Köln (0 goals | 1.19 xG):** Created a handful of high-value looks right on the edge of the six-yard box, but lacked finishing volume and composure.

---

## Project 2: Squad Passing Profile — Bayer Leverkusen (2023/24 Bundesliga)
**Data: StatsBomb Open Data (34 Bundesliga matches, min. 500 mins estimated)** · Notebook: [`leverkusen_squad_passing_profile.ipynb`](leverkusen_squad_passing_profile.ipynb)

![Bayer Leverkusen 2023/24 Squad Passing Profile](leverkusen_squad_passing_profile.png)

### Key Takeaways
* **Florian Wirtz** dominates both axes, leading the squad in progressive passes completed per 90 while ranking second in key passes.
* **Jonas Hofmann** tops the squad in shot assists per 90, while **Granit Xhaka**, **Exequiel Palacios**, and **Edmond Tapsoba** drive deep progression.
* **Note on methodology:** Minutes played are estimated from each player's first-to-last event span per match (`max_minute - min_minute`) rather than official substitution timestamps.

---

## Project 3: Expected Goals (xG) Model & Calibration
**Data: StatsBomb Open Data (Bundesliga 23/24, World Cup 2022, La Liga 20/21)** · Notebook: [`xg_model_statsbomb.ipynb`](xg_model_statsbomb.ipynb)

![xG Model Calibration Curve](xg_calibration_curve.png)

### Approach
Trained two models from scratch using geometric and contextual shot features (`distance`, `angle`, `is_header`, `is_first_time`, `under_pressure`), excluding penalties, and benchmarked them against StatsBomb's proprietary `shot_statsbomb_xg`.

### Test Set Results
| Model | AUC | LogLoss | Brier Score |
| :--- | :---: | :---: | :---: |
| **Logistic Regression** | 0.8154 | 0.2882 | 0.0848 |
| **HistGradientBoosting** | 0.7496 | 0.3083 | 0.0877 |
| **StatsBomb xG (benchmark)** | 0.8583 | 0.2491 | 0.0726 |

### Key Takeaways
* The simpler, interpretable **Logistic Regression** model outperformed **HistGradientBoosting** across all three metrics on this sample.
* Both custom models produce well-calibrated probabilities across the low-to-mid xG range (0.00–0.20).
* **Honest limitation:** Without freeze-frame defender/goalkeeper coordinates, the models cannot capture shot-blocking or keeper positioning the way commercial xG models do.

---

## Tech Stack
`Python` · `statsbombpy` · `mplsoccer` · `pandas` · `scikit-learn` · `matplotlib`
