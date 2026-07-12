# ==========================================================
# ALERT GENERATION
# ==========================================================

import pandas as pd


def generate_alerts(df):

    alerts = []

    for _, row in df.iterrows():

        if row["RiskScore"] >= 80:

            level = "Critical"

            message = "Immediate intervention required."

        elif row["RiskScore"] >= 60:

            level = "High"

            message = "High sanitation risk."

        elif row["RiskScore"] >= 40:

            level = "Medium"

            message = "Regular monitoring required."

        else:

            level = "Low"

            message = "Healthy sanitation behaviour."

        alerts.append({

            "Twin_ID": row["Twin_ID"],

            "Alert_Level": level,

            "Message": message

        })

    return alerts