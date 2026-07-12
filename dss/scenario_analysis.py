# ==========================================================
# SANITATION DIGITAL TWIN DSS
# SCENARIO ANALYSIS
# File : dss/scenario_analysis.py
# ==========================================================

import pandas as pd

# ==========================================================
# SCENARIO ANALYSIS ENGINE
# ==========================================================

def generate_scenarios(df):
    """
    Generates different sanitation improvement scenarios.

    Input
    -----
    DataFrame after Intervention Engine

    Output
    ------
    Scenario Analysis Table
    """

    scenario_df = df.copy()

    # ------------------------------------------------------
    # Calculate Current Average Risk
    # ------------------------------------------------------

    current_risk = round(scenario_df["RiskScore"].mean(), 2)

    # ------------------------------------------------------
    # Scenario 1
    # Awareness Campaign
    # ------------------------------------------------------

    awareness_risk = round(current_risk * 0.90, 2)

    # ------------------------------------------------------
    # Scenario 2
    # Water Supply Improvement
    # ------------------------------------------------------

    water_risk = round(current_risk * 0.82, 2)

    # ------------------------------------------------------
    # Scenario 3
    # Toilet Construction
    # ------------------------------------------------------

    toilet_risk = round(current_risk * 0.70, 2)

    # ------------------------------------------------------
    # Scenario 4
    # Combined Intervention
    # ------------------------------------------------------

    combined_risk = round(current_risk * 0.55, 2)

    # ------------------------------------------------------
    # Calculate Improvement %
    # ------------------------------------------------------

    awareness_improvement = round(
        ((current_risk - awareness_risk) / current_risk) * 100,
        2
    )

    water_improvement = round(
        ((current_risk - water_risk) / current_risk) * 100,
        2
    )

    toilet_improvement = round(
        ((current_risk - toilet_risk) / current_risk) * 100,
        2
    )

    combined_improvement = round(
        ((current_risk - combined_risk) / current_risk) * 100,
        2
    )

    # ------------------------------------------------------
    # Build Scenario Table
    # ------------------------------------------------------

    scenarios = pd.DataFrame({

        "Scenario": [

            "Current Situation",

            "Awareness Campaign",

            "Water Supply Improvement",

            "Toilet Construction",

            "Combined Intervention"

        ],

        "Average_RiskScore": [

            current_risk,

            awareness_risk,

            water_risk,

            toilet_risk,

            combined_risk

        ],

        "Improvement (%)": [

            0,

            awareness_improvement,

            water_improvement,

            toilet_improvement,

            combined_improvement

        ]

    })

    # ------------------------------------------------------
    # Predicted Probability
    # ------------------------------------------------------

    probability = [

        0.45,

        0.63,

        0.72,

        0.84,

        0.96

    ]

    scenarios["Predicted_Probability"] = probability

    # ------------------------------------------------------
    # Recommendation
    # ------------------------------------------------------

    recommendation = []

    for _, row in scenarios.iterrows():

        if row["Predicted_Probability"] >= 0.90:

            recommendation.append("Highly Recommended")

        elif row["Predicted_Probability"] >= 0.75:

            recommendation.append("Recommended")

        elif row["Predicted_Probability"] >= 0.60:

            recommendation.append("Moderately Effective")

        else:

            recommendation.append("Low Impact")

    scenarios["Recommendation"] = recommendation

    return scenarios