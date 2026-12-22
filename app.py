import streamlit as st
import numpy as np
import pandas as pd
import joblib
import matplotlib.pyplot as plt
from mplsoccer import VerticalPitch

st.set_page_config(page_title="Interactive xG Explorer", page_icon="⚽", layout="wide")

st.title("Interactive Expected Goals (xG) Explorer")
st.caption("Powered by a Logistic Regression model trained on StatsBomb Open Data (Bundesliga 23/24, World Cup 2022, La Liga 20/21)")

@st.cache_resource
def load_model():
    return joblib.load("xg_logreg_model.pkl")

model = load_model()

col1, col2 = st.columns([1, 1.3], gap="large")

with col1:
    st.subheader("Shot Coordinates (StatsBomb 120×80 pitch)")
    shot_x = st.slider(
        "Distance from own goal (x)",
        min_value=60.0,
        max_value=119.5,
        value=108.0,
        step=0.5,
        help="120 is the goal line, 102 is the edge of the penalty box, 108 is the penalty spot."
    )
    shot_y = st.slider(
        "Lateral position (y)",
        min_value=0.0,
        max_value=80.0,
        value=40.0,
        step=0.5,
        help="40 is dead center. Goalposts are at y=36 and y=44."
    )

    st.subheader("Shot Context")
    is_header = st.checkbox("Header", value=False)
    is_first_time = st.checkbox("First-time shot", value=True)
    under_pressure = st.checkbox("Under defensive pressure", value=False)

    goal_x, goal_y = 120.0, 40.0
    dx = goal_x - shot_x
    dy = goal_y - shot_y
    distance = np.sqrt(dx**2 + dy**2)

    ang_a = np.arctan2(44.0 - shot_y, dx)
    ang_b = np.arctan2(36.0 - shot_y, dx)
    angle = np.abs(ang_a - ang_b)
    angle_deg = np.degrees(angle)

    X_input = pd.DataFrame([{
        "distance": distance,
        "angle": angle,
        "is_header": int(is_header),
        "is_first_time": int(is_first_time),
        "under_pressure": int(under_pressure)
    }])

    pred_xg = model.predict_proba(X_input)[0, 1]

    st.divider()
    m1, m2, m3 = st.columns(3)
    m1.metric("Predicted xG", f"{pred_xg:.3f}")
    m2.metric("Distance (yd)", f"{distance:.1f}")
    m3.metric("Goal Angle (°)", f"{angle_deg:.1f}°")

    st.caption(
        "Excludes freeze-frame defender/goalkeeper coordinates, so wide-open chances "
        "or heavily blocked shots won't reflect keeper positioning."
    )

with col2:
    pitch = VerticalPitch(
        pitch_type="statsbomb",
        half=True,
        pitch_color="#121619",
        line_color="#4e605b",
        linewidth=1.5,
        goal_type="box"
    )
    fig, ax = pitch.draw(figsize=(7, 6.5))
    fig.patch.set_facecolor("#121619")

    pitch.lines(shot_x, shot_y, 120, 36, ax=ax, color="#4cc9f0", lw=1.5, ls="--", alpha=0.7)
    pitch.lines(shot_x, shot_y, 120, 44, ax=ax, color="#4cc9f0", lw=1.5, ls="--", alpha=0.7)
    ax.fill(
        [shot_y, 36, 44],
        [shot_x, 120, 120],
        color="#4cc9f0",
        alpha=0.14
    )

    size = 120 + (pred_xg * 1400)
    color = "#e32221" if pred_xg >= 0.25 else ("#ffd166" if pred_xg >= 0.10 else "#4cc9f0")
    pitch.scatter(shot_x, shot_y, s=size, color=color, edgecolors="white", linewidth=1.8, zorder=5, ax=ax)

    ax.set_title(f"Shot Sightline & xG: {pred_xg:.3f}", color="white", fontsize=13, fontweight="bold", pad=12)
    st.pyplot(fig)
