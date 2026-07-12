# ==========================================================
# SANITATION DIGITAL TWIN DSS
# VILLAGE SUMMARY MODULE
# ==========================================================

import pandas as pd


# ==========================================================
# FUNCTION
# ==========================================================

def get_village_summary(df):
    """
    Generates village level statistics.

    Input
    -----
    df : Final Digital Twin dataframe

    Output
    ------
    Dictionary containing all village KPIs
    """

    summary = {}

    # =====================================================
    # TOTAL HOUSEHOLDS
    # =====================================================

    summary["total_households"] = len(df)

    # =====================================================
    # TOILET OWNERSHIP
    # =====================================================

    if "TO" in df.columns:

        toilet_owner = (df["TO"] == 1).sum()

        summary["toilet_ownership"] = round(
            toilet_owner * 100 / len(df),
            2
        )

    else:

        summary["toilet_ownership"] = 0

    # =====================================================
    # TOILET USAGE
    # =====================================================

    if "TU" in df.columns:

        toilet_users = (df["TU"] == 1).sum()

        summary["toilet_usage"] = round(
            toilet_users * 100 / len(df),
            2
        )

    else:

        summary["toilet_usage"] = 0

    # =====================================================
    # OPEN DEFECATION
    # =====================================================

    if "OD" in df.columns:

        od = (df["OD"] == 1).sum()

        summary["open_defecation"] = round(
            od * 100 / len(df),
            2
        )

    else:

        summary["open_defecation"] = 0

    # =====================================================
    # WATER ACCESS
    # =====================================================

    if "WA" in df.columns:

        summary["average_water"] = round(
            df["WA"].mean(),
            2
        )

    else:

        summary["average_water"] = 0

    # =====================================================
    # AWARENESS
    # =====================================================

    if "Awareness" in df.columns:

        summary["average_awareness"] = round(
            df["Awareness"].mean(),
            2
        )

    else:

        summary["average_awareness"] = 0

    # =====================================================
    # RISK SCORE
    # =====================================================

    if "RiskScore" in df.columns:

        summary["average_risk"] = round(
            df["RiskScore"].mean(),
            2
        )

    else:

        summary["average_risk"] = 0

    # =====================================================
    # FUTURE RISK
    # =====================================================

    if "Future_RiskScore" in df.columns:

        summary["future_risk"] = round(
            df["Future_RiskScore"].mean(),
            2
        )

    else:

        summary["future_risk"] = 0

    # =====================================================
    # HEALTH INDEX
    # =====================================================

    if "Twin_Health_Score" in df.columns:

        summary["health_index"] = round(
            df["Twin_Health_Score"].mean(),
            2
        )

    else:

        summary["health_index"] = 0

    # =====================================================
    # TOTAL CLUSTERS
    # =====================================================

    if "Cluster_ID" in df.columns:

        summary["total_clusters"] = df["Cluster_ID"].nunique()

    else:

        summary["total_clusters"] = 0

    # =====================================================
    # RISK CLASS COUNT
    # =====================================================

    if "RiskClass" in df.columns:

        summary["high_risk"] = len(
            df[df["RiskClass"] == "High"]
        )

        summary["medium_risk"] = len(
            df[df["RiskClass"] == "Medium"]
        )

        summary["low_risk"] = len(
            df[df["RiskClass"] == "Low"]
        )

    else:

        summary["high_risk"] = 0
        summary["medium_risk"] = 0
        summary["low_risk"] = 0

    # =====================================================
    # ODF SCORE
    # =====================================================

    if "ODF_Score" in df.columns:

        summary["odf_score"] = round(
            df["ODF_Score"].mean(),
            2
        )

    else:

        summary["odf_score"] = 0

    return summary