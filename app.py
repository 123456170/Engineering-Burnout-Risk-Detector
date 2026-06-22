import streamlit as st
import numpy as np
import pandas as pd

st.set_page_config(page_title="Burnout Risk Detector", layout="wide")

st.title("🧠 Engineering Burnout Risk Detector (MVP)")
st.write("Simulated analytics based on anonymized engineering activity signals.")

# -----------------------------
# INPUT SECTION
# -----------------------------
st.header("Input Developer Signal Data")

commit_freq = st.slider("Git commits per week", 0, 200, 40)
after_hours_ratio = st.slider("After-hours work ratio (%)", 0, 100, 20)
pr_size = st.slider("Average PR size (lines changed)", 10, 2000, 300)
pr_review_participation = st.slider("PR review participation (%)", 0, 100, 70)
slack_sentiment = st.slider("Slack sentiment score (-1 negative to +1 positive)", -1.0, 1.0, 0.2)
meeting_hours = st.slider("Meeting hours per week", 0, 60, 15)
ticket_velocity = st.slider("Ticket completion rate (%)", 0, 100, 75)

# -----------------------------
# SCORING LOGIC (HEURISTIC)
# -----------------------------
def compute_score():
    score = 0

    # After-hours work
    score += after_hours_ratio * 0.35

    # Low sentiment
    score += (1 - (slack_sentiment + 1) / 2) * 25

    # High meetings
    score += (meeting_hours / 60) * 15

    # Reduced PR participation
    score += (100 - pr_review_participation) * 0.2

    # Very large PRs (stress indicator)
    if pr_size > 800:
        score += 10
    elif pr_size > 1200:
        score += 20

    # Low ticket velocity
    score += (100 - ticket_velocity) * 0.2

    # Very low commits OR excessive commits both can signal stress
    if commit_freq < 10:
        score += 15
    elif commit_freq > 150:
        score += 10

    return min(round(score, 2), 100)


def burnout_stage(score):
    if score < 20:
        return "Honeymoon"
    elif score < 40:
        return "Onset of Stress"
    elif score < 60:
        return "Chronic Stress"
    elif score < 80:
        return "Burnout"
    else:
        return "Habitual Burnout"


def trajectory(score):
    if score < 40:
        return "Low short-term risk"
    elif score < 60:
        return "Possible resignation risk in 3–6 months"
    elif score < 80:
        return "High risk in 4–8 weeks"
    else:
        return "Critical risk in 2–4 weeks"


# -----------------------------
# OUTPUT
# -----------------------------
if st.button("Analyze Burnout Risk"):
    score = compute_score()
    stage = burnout_stage(score)
    risk = trajectory(score)

    st.subheader("📊 Burnout Risk Score")
    st.metric(label="Risk Score (0–100)", value=score)

    st.subheader("🧭 Burnout Stage")
    st.success(stage)

    st.subheader("⏳ Predicted Trajectory")
    st.warning(risk)

    st.subheader("🔎 Key Indicators")

    indicators = []
    if after_hours_ratio > 40:
        indicators.append("High after-hours work load")
    if slack_sentiment < 0:
        indicators.append("Negative communication sentiment")
    if meeting_hours > 30:
        indicators.append("Excessive meeting load")
    if pr_review_participation < 50:
        indicators.append("Low PR engagement")
    if ticket_velocity < 50:
        indicators.append("Reduced delivery throughput")

    if not indicators:
        indicators.append("No strong burnout signals detected")

    st.write(indicators)

    st.subheader("🛠 Manager Intervention Plan")

    interventions = [
        "Reduce meeting load by 30–50% for the next sprint",
        "Redistribute high-complexity tasks across the team",
        "Encourage 1:1 check-in focused on workload sustainability",
        "Enforce 'no after-hours Slack expectation' policy for 1–2 weeks",
        "Rebalance PR ownership to avoid isolation on large tasks"
    ]

    for i in interventions:
        st.write("•", i)

    st.subheader("🔒 Privacy Note")
    st.info("No personally identifiable data is used. All metrics are aggregated and anonymized.")