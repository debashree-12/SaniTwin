# ==========================================================
# SANITATION DIGITAL TWIN DSS
# DASHBOARD API
# ----------------------------------------------------------
# This file controls the entire Decision Support System.
# It does NOT perform any calculations.
# It only collects outputs from all DSS modules.
# ==========================================================

import os
import pandas as pd

# ----------------------------------------------------------
# IMPORT DSS MODULES
# ----------------------------------------------------------
from dss.village_summary import get_village_summary

from dss.household_summary import get_household_summary

from dss.priority_ranking import assign_priority

from dss.recommendation_engine import generate_recommendations

from dss.intervention_engine import generate_interventions

from dss.scenario_analysis import generate_scenarios

from dss.cost_benefit_analysis import calculate_cost_benefit

from dss.explainable_decision import explain_decision

from dss.alert_generation import generate_alerts

from dss.notification import generate_notifications

from dss.report_generator import generate_reports

from dss.decision_support_engine import generate_decision_support
from system_dynamics import intervention

# ==========================================================
# MAIN DASHBOARD FUNCTION
# ==========================================================

def load_dashboard():

    """
    Main function of Decision Support System.

    This function loads the Digital Twin dataset,
    executes every DSS module,
    and returns one dictionary to Flask.
    """

    # ------------------------------------------------------
    # PROJECT ROOT
    # ------------------------------------------------------

    BASE_DIR = os.path.dirname(os.path.dirname(__file__))

    DATA_PATH = os.path.join(
        BASE_DIR,
        "data",
        "processed",
        "Final_BN_SD_DigitalTwin.csv"
    )

    # ------------------------------------------------------
    # LOAD DATASET
    # ------------------------------------------------------

    df = pd.read_csv(DATA_PATH)

    # ------------------------------------------------------
    # MODULE 1
    # Village Summary
    # ------------------------------------------------------

    village = get_village_summary(df)

    # ------------------------------------------------------
    # MODULE 2
    # Household Summary
    # ------------------------------------------------------

    households = get_household_summary(df)


    # ------------------------------------------------------
# Priority Ranking
# ------------------------------------------------------

    priority = assign_priority(households)

# ------------------------------------------------------
# Recommendation Engine
# ------------------------------------------------------

    recommendation = generate_recommendations(priority)

# ------------------------------------------------------
# Decision Support
# ------------------------------------------------------

    decision_table = generate_decision_support(recommendation)

    # ------------------------------------------------------
    # MODULE 5
    # Intervention Engine
    # ------------------------------------------------------

    intervention = generate_interventions(recommendation)

    # ------------------------------------------------------
    # MODULE 6
    # Scenario Analysis
    # ------------------------------------------------------

    scenario = generate_scenarios(df)

    # ------------------------------------------------------
    # MODULE 7
    # Cost Benefit Analysis
    # ------------------------------------------------------

    cost = calculate_cost_benefit(df)

    # ------------------------------------------------------
    # MODULE 8
    # Explainable Decision
    # ------------------------------------------------------

    explanation = explain_decision(df)

    # ------------------------------------------------------
    # MODULE 9
    # Alert Generation
    # ------------------------------------------------------

    alerts = generate_alerts(df)

    # ------------------------------------------------------
    # MODULE 10
    # Notification System
    # ------------------------------------------------------

    notifications = generate_notifications(alerts)

    # ------------------------------------------------------
    # MODULE 11
    # Reports
    # ------------------------------------------------------

    reports = generate_reports(decision_table)
    
    
    # ======================================================
# ADD CHART DATA HERE
# ======================================================

# Priority Distribution
    priority_counts = priority["Final_Priority"].value_counts()

    priority_labels = priority_counts.index.tolist()
    priority_values = priority_counts.values.tolist()


# Risk Distribution
    risk_counts = households["Risk_Level"].value_counts()

    risk_labels = risk_counts.index.tolist()
    risk_values = risk_counts.values.tolist()


# Recommendation Distribution
    recommendation_counts = recommendation["Final_Recommendation"].value_counts()

    recommendation_labels = recommendation_counts.index.tolist()
    recommendation_values = recommendation_counts.values.tolist()


# Intervention Distribution
    intervention_counts = intervention["Intervention"].value_counts()

    intervention_labels = intervention_counts.index.tolist()
    intervention_values = intervention_counts.values.tolist()


# Scenario Analysis
    scenario_labels = scenario["Scenario"].tolist()
    scenario_values = scenario["Future_Risk"].tolist()


# Cost Benefit Analysis
    cost_labels = cost["Activity"].tolist()
    benefit_values = cost["Benefit"].tolist()
    cost_values = cost["Cost"].tolist()

    # ------------------------------------------------------
    # RETURN EVERYTHING
    # ------------------------------------------------------

    dashboard = {

    # ==========================================
    # Main Tables
    # ==========================================

    "village_summary": village,

    "household_summary": households,

    "priority": priority,

    "recommendation": recommendation,

    "decision_table": decision_table,

    "intervention": intervention,

    "scenario": scenario,

    "cost": cost,

    "explanation": explanation,

    "alerts": alerts,

    "notifications": notifications,

    "reports": reports,

    # ==========================================
    # Chart Variables
    # ==========================================

    "priority_labels": priority_labels,
    "priority_values": priority_values,

    "risk_labels": risk_labels,
    "risk_values": risk_values,

    "recommendation_labels": recommendation_labels,
    "recommendation_values": recommendation_values,

    "intervention_labels": intervention_labels,
    "intervention_values": intervention_values,

    "scenario_labels": scenario_labels,
    "scenario_values": scenario_values,

    "cost_labels": cost_labels,
    "benefit_values": benefit_values,
    "cost_values": cost_values

    }

    return dashboard