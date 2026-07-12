# ==========================================================
# SANITATION DIGITAL TWIN DSS
# EXPLAINABLE AI
# File : dss/explainable_decision.py
# ==========================================================

import pandas as pd


def explain_decision(df):

    data = df.copy()

    explanations = []

    for _, row in data.iterrows():

        reasons = []

        if row["RiskScore"] >= 70:
            reasons.append("Very High Risk Score")

        if row["TU"] == 0:
            reasons.append("Toilet Not Used")

        if row["WA"] == 0:
            reasons.append("Poor Water Availability")

        if row["AW"] == 0:
            reasons.append("Low Awareness")

        if row["SI"] == 0:
            reasons.append("Weak Social Influence")

        if row["RiskScore"] < 30:
            reasons.append("Healthy Sanitation Behaviour")

        explanations.append({

            "Twin_ID": row["Twin_ID"],

            "RiskScore": round(row["RiskScore"],2),

            "Explanation": ", ".join(reasons)

        })

    return explanations