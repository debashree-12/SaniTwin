# ==========================================================
# SANITATION DIGITAL TWIN DSS
# DECISION SUPPORT ENGINE
# File : dss/decision_support_engine.py
# ==========================================================

import pandas as pd

# ==========================================================
# GENERATE FINAL DECISION SUPPORT TABLE
# ==========================================================

def generate_decision_support(df):
    """
    Converts recommendation results into the
    final Decision Support Table.

    Input
    -----
    DataFrame produced by recommendation_engine.py

    Output
    ------
    DataFrame ready for DSS Dashboard.
    """

    decision = df.copy()

    # ------------------------------------------------------
    # Required Columns
    # ------------------------------------------------------

    required_columns = [

        "Twin_ID",
        "RiskScore",
        "RiskClass",
        "Final_Priority",
        "Final_Recommendation"

    ]

    # ------------------------------------------------------
    # Create Missing Columns (if necessary)
    # ------------------------------------------------------

    for col in required_columns:

        if col not in decision.columns:

            decision[col] = ""

    # ------------------------------------------------------
    # Sort by Priority then Risk
    # ------------------------------------------------------

    priority_order = {

        "Critical": 1,
        "Very High": 2,
        "High": 3,
        "Medium": 4,
        "Low": 5

    }

    decision["Priority_Order"] = (

        decision["Final_Priority"]

        .map(priority_order)

        .fillna(6)

    )

    decision = (

        decision

        .sort_values(

            by=["Priority_Order", "RiskScore"],

            ascending=[True, False]

        )

        .reset_index(drop=True)

    )

    # ------------------------------------------------------
    # Household Rank
    # ------------------------------------------------------

    decision["Rank"] = range(1, len(decision) + 1)

    # ------------------------------------------------------
    # Keep Dashboard Columns
    # ------------------------------------------------------

    decision = decision[

        [

            "Rank",
            "Twin_ID",
            "RiskScore",
            "RiskClass",
            "Final_Priority",
            "Final_Recommendation"

        ]

    ]

    return decision