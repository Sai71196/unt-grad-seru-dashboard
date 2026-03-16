import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Graduate Well-being Dashboard", layout="wide")

st.title("Graduate Student Mental Health Dashboard")
st.write("Interactive summary of your analysis")

# -----------------------------
# Section 1: Overall well-being
# -----------------------------
st.header("1. Average Health and Well-being Scores")

wellbeing_scores = pd.DataFrame({
    "Dimension": ["Mental Health", "Emotional Well-being", "Physical Health"],
    "Average Score": [3.56, 3.52, 3.69]
})

fig, ax = plt.subplots(figsize=(7,4))
ax.bar(wellbeing_scores["Dimension"], wellbeing_scores["Average Score"], color=["#4C72B0", "#55A868", "#C44E52"])
ax.set_ylim(0,5)
ax.set_ylabel("Average Score (1=Very poor, 5=Very good)")
ax.set_title("Average Health and Well-being Scores")

st.pyplot(fig)

# --------------------------------------
# Section 2: Mental health by international status
# --------------------------------------
st.header("2. Mental Health by International Status")

intl_df = pd.DataFrame({
    "Group": ["Domestic", "International"],
    "Mental Health": [3.50, 3.62]
})

fig, ax = plt.subplots(figsize=(6,4))
ax.bar(intl_df["Group"], intl_df["Mental Health"], color=["#6baed6", "#fd8d3c"])
ax.set_ylim(0,5)
ax.set_ylabel("Average Mental Health Score")
ax.set_title("Mental Health by International Status")

st.pyplot(fig)

# --------------------------------------
# Section 3: Mental health by sleep hours
# --------------------------------------
st.header("3. Mental Health by Sleep Hours")

sleep_df = pd.DataFrame({
    "Sleep Hours": ["4 or less", "5", "6", "7", "8", "9 or more"],
    "Mental Health": [3.11, 3.31, 3.46, 3.72, 3.77, 4.04]
})

fig, ax = plt.subplots(figsize=(8,4))
ax.plot(sleep_df["Sleep Hours"], sleep_df["Mental Health"], marker="o", linewidth=2, color="#2A9D8F")
ax.set_ylim(1,5)
ax.set_ylabel("Average Mental Health Score")
ax.set_xlabel("Hours of Sleep")
ax.set_title("Average Mental Health by Sleep Hours")
ax.grid(True, alpha=0.3)

st.pyplot(fig)

# --------------------------------------
# Section 4: Key drivers of mental health
# --------------------------------------
st.header("4. Key Drivers of Mental Health")

drivers_df = pd.DataFrame({
    "Predictor": [
        "Financial Stress (Bills)",
        "Healthcare Affordability",
        "Exercise",
        "Sleep Hours",
        "Meditation"
    ],
    "Effect": [-0.15, -0.11, 0.07, 0.11, 0.11]
})

fig, ax = plt.subplots(figsize=(8,5))
colors = ["#d62828" if x < 0 else "#2a9d8f" for x in drivers_df["Effect"]]
ax.barh(drivers_df["Predictor"], drivers_df["Effect"], color=colors)
ax.axvline(0, color="black")
ax.set_title("Key Drivers of Graduate Student Mental Health")
ax.set_xlabel("Effect on Mental Health Score")

st.pyplot(fig)

# --------------------------------------
# Final summary
# --------------------------------------
st.header("5. Summary")
st.write("""
- Graduate students reported moderately positive health and well-being.
- International students reported slightly higher mental health scores.
- Financial stress was negatively associated with mental health.
- Sleep, exercise, and meditation were positively associated with mental health.
""")
