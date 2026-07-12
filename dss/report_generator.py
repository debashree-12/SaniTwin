# ==========================================================
# REPORT GENERATOR
# ==========================================================

import pandas as pd
import os


def generate_reports(df):

    """
    Generates all DSS reports and stores them in
    Sanitation_Digital_Twin/reports/
    """

    BASE_DIR = os.path.dirname(os.path.dirname(__file__))

    REPORT_FOLDER = os.path.join(BASE_DIR, "reports")

    os.makedirs(REPORT_FOLDER, exist_ok=True)

    # =====================================================
    # 1. Village Summary Report
    # =====================================================

    village_summary = pd.DataFrame({

        "Total Households": [len(df)],

        "Average Risk Score": [round(df["RiskScore"].mean(), 2)],

        "Average Health Score": [round(df["Twin_Health_Score"].mean(), 2)],

        "High Risk Families": [len(df[df["RiskClass"] == "High"])],

        "Medium Risk Families": [len(df[df["RiskClass"] == "Medium"])],

        "Low Risk Families": [len(df[df["RiskClass"] == "Low"])]

    })

    village_summary.to_csv(

        os.path.join(REPORT_FOLDER, "Village_Report.csv"),

        index=False

    )

    # =====================================================
    # 2. Decision Support Report
    # =====================================================

    decision_columns = [

        "Twin_ID",

        "RiskScore",

        "RiskClass",

        "Final_Priority",

        "Final_Recommendation"

    ]

    decision_report = df[decision_columns].copy()

    decision_report.to_csv(

        os.path.join(REPORT_FOLDER, "Decision_Report.csv"),

        index=False

    )

    # =====================================================
    # 3. Priority Report
    # =====================================================

    priority_report = decision_report.sort_values(

        by="RiskScore",

        ascending=False

    )

    priority_report.to_csv(

        os.path.join(REPORT_FOLDER, "Priority_Report.csv"),

        index=False

    )

    # =====================================================
    # 4. Cost Report
    # =====================================================

    cost_report = pd.DataFrame({

        "Activity": [

            "Construct Toilet",

            "Repair Toilet",

            "Awareness Campaign",

            "Water Supply Improvement"

        ],

        "Estimated Cost (₹)": [

            12000,

            4000,

            2500,

            8000

        ],

        "Expected Benefit": [

            "High",

            "Medium",

            "High",

            "High"

        ],

        "ROI (%)": [

            180,

            140,

            210,

            195

        ]

    })

    cost_report.to_csv(

        os.path.join(REPORT_FOLDER, "Cost_Report.csv"),

        index=False

    )

    # =====================================================
    # 5. Alert Report
    # =====================================================

    alert_report = pd.DataFrame({

        "Twin_ID": df["Twin_ID"],

        "Risk Class": df["RiskClass"],

        "Alert Level": df["RiskClass"].replace({

            "High": "Critical",

            "Medium": "Warning",

            "Low": "Normal"

        }),

        "Alert Message": df["RiskClass"].replace({

            "High": "Immediate intervention required",

            "Medium": "Needs monitoring",

            "Low": "No immediate action"

        })

    })

    alert_report.to_csv(

        os.path.join(REPORT_FOLDER, "Alert_Report.csv"),

        index=False

    )

    # =====================================================
    # Return filenames
    # =====================================================

    return {

        "village_report": "Village_Report.csv",

        "priority_report": "Priority_Report.csv",

        "cost_report": "Cost_Report.csv",

        "alert_report": "Alert_Report.csv",

        "decision_report": "Decision_Report.csv"

    }