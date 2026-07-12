# ==========================================================
# INTERVENTION ENGINE
# ==========================================================

import pandas as pd


def generate_interventions(df):
    """
    Generate intervention plans based on priority.
    """

    intervention_list = []

    for _, row in df.iterrows():

        priority = row["Final_Priority"]

        if priority == "Critical":

            intervention = "Immediate Toilet Construction"
            budget = 25000
            impact = "Very High"

        elif priority == "High":

            intervention = "Awareness + Toilet Repair"
            budget = 15000
            impact = "High"

        elif priority == "Medium":

            intervention = "Behaviour Change Campaign"
            budget = 8000
            impact = "Medium"

        else:

            intervention = "Routine Monitoring"
            budget = 2000
            impact = "Low"

        intervention_list.append({

            "Village": row.get("Village", "Laxmipur"),

            "Twin_ID": row["Twin_ID"],

            "Intervention": intervention,

            "Budget": budget,

            "Expected_Impact": impact

        })

    return pd.DataFrame(intervention_list)