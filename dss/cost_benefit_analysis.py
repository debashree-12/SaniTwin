# ==========================================================
# SANITATION DIGITAL TWIN DSS
# COST BENEFIT ANALYSIS
# File : dss/cost_benefit_analysis.py
# ==========================================================

import pandas as pd

# ==========================================================
# COST BENEFIT ANALYSIS
# ==========================================================

def calculate_cost_benefit(df):
    """
    Calculates intervention cost and expected benefit.

    Input
    -----
    Household DataFrame

    Output
    ------
    Cost Benefit Analysis Table
    """

    cost_table = []

    # ------------------------------------------------------
    # Intervention Costs (Approximate Values)
    # ------------------------------------------------------

    intervention_cost = {

        "Routine Monitoring": 500,

        "Awareness Campaign": 2000,

        "Water Supply Improvement": 8000,

        "Toilet Construction": 15000,

        "Combined Intervention": 25000

    }

    # ------------------------------------------------------
    # Risk Reduction (%)
    # ------------------------------------------------------

    risk_reduction = {

        "Routine Monitoring": 5,

        "Awareness Campaign": 15,

        "Water Supply Improvement": 28,

        "Toilet Construction": 45,

        "Combined Intervention": 60

    }

    # ------------------------------------------------------
    # Benefit Score
    # ------------------------------------------------------

    benefit_score = {

        "Routine Monitoring": 1500,

        "Awareness Campaign": 6000,

        "Water Supply Improvement": 16000,

        "Toilet Construction": 28000,

        "Combined Intervention": 45000

    }

    # ------------------------------------------------------
    # Generate Table
    # ------------------------------------------------------

    for intervention in intervention_cost.keys():

        cost = intervention_cost[intervention]

        benefit = benefit_score[intervention]

        bcr = round(benefit / cost, 2)

        cost_table.append({

            "Intervention": intervention,

            "Estimated_Cost": cost,

            "Expected_Risk_Reduction (%)":
                risk_reduction[intervention],

            "Estimated_Benefit": benefit,

            "Benefit_Cost_Ratio": bcr

        })

    result = pd.DataFrame(cost_table)

    # ------------------------------------------------------
    # Recommendation
    # ------------------------------------------------------

    recommendation = []

    for _, row in result.iterrows():

        if row["Benefit_Cost_Ratio"] >= 2:

            recommendation.append("Highly Cost Effective")

        elif row["Benefit_Cost_Ratio"] >= 1.5:

            recommendation.append("Cost Effective")

        else:

            recommendation.append("Low Return")

    result["Recommendation"] = recommendation

    return result