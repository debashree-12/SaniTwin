# ==========================================================
# SANITATION DIGITAL TWIN DSS
# HOUSEHOLD SUMMARY MODULE
# ==========================================================

import pandas as pd


# ==========================================================
# HOUSEHOLD SUMMARY
# ==========================================================

def get_household_summary(df):

    """
    Create household level summary.

    Parameters
    ----------
    df : Final Digital Twin Dataset

    Returns
    -------
    List of dictionaries
    """

    households = []

    for _, row in df.iterrows():

        house = {}

        # ==================================================
        # BASIC INFORMATION
        # ==================================================

        if "Twin_ID" in df.columns:
            house["Twin_ID"] = row["Twin_ID"]
        else:
            house["Twin_ID"] = "-"

        if "Household_ID" in df.columns:
            house["Household_ID"] = row["Household_ID"]
        else:
            house["Household_ID"] = "-"

        if "Village" in df.columns:
            house["Village"] = row["Village"]
        else:
            house["Village"] = "Laxmipur"

        # ==================================================
        # LOCATION
        # ==================================================

        if "Latitude" in df.columns:
            house["Latitude"] = row["Latitude"]
        else:
            house["Latitude"] = None

        if "Longitude" in df.columns:
            house["Longitude"] = row["Longitude"]
        else:
            house["Longitude"] = None

        # ==================================================
        # CLUSTER
        # ==================================================

        if "Cluster_ID" in df.columns:
            house["Cluster_ID"] = row["Cluster_ID"]
        else:
            house["Cluster_ID"] = -1

        # ==================================================
        # SANITATION VARIABLES
        # ==================================================

        if "TO" in df.columns:
            house["Toilet_Ownership"] = row["TO"]
        else:
            house["Toilet_Ownership"] = 0

        if "TU" in df.columns:
            house["Toilet_Usage"] = row["TU"]
        else:
            house["Toilet_Usage"] = 0

        if "WA" in df.columns:
            house["Water_Availability"] = row["WA"]
        else:
            house["Water_Availability"] = 0

        if "Awareness" in df.columns:
            house["Awareness"] = row["Awareness"]
        else:
            house["Awareness"] = 0

        if "OD" in df.columns:
            house["Open_Defecation"] = row["OD"]
        else:
            house["Open_Defecation"] = 0

        # ==================================================
        # RISK
        # ==================================================

        if "RiskScore" in df.columns:
            house["RiskScore"] = round(
                row["RiskScore"], 2
            )
        else:
            house["RiskScore"] = 0

        if "RiskClass" in df.columns:
            house["RiskClass"] = row["RiskClass"]
        else:
            house["RiskClass"] = "Unknown"

        # ==================================================
        # FUTURE RISK
        # ==================================================

        if "Future_RiskScore" in df.columns:
            house["FutureRisk"] = round(
                row["Future_RiskScore"], 2
            )
        else:
            house["FutureRisk"] = 0

        # ==================================================
        # DIGITAL TWIN
        # ==================================================

        if "Twin_Health_Score" in df.columns:
            house["TwinHealth"] = round(
                row["Twin_Health_Score"], 2
            )
        else:
            house["TwinHealth"] = 0

        if "Twin_Status" in df.columns:
            house["TwinStatus"] = row["Twin_Status"]
        else:
            house["TwinStatus"] = "Healthy"

        # ==================================================
        # PLACE HOLDERS
        # These will be updated by other DSS modules
        # ==================================================

        house["Priority"] = ""

        house["Recommendation"] = ""

        house["Intervention"] = ""

        house["Alert"] = ""

        house["Explanation"] = ""

        households.append(house)

    return households