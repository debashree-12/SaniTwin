"""
=========================================================
UTILITY FUNCTIONS
=========================================================
"""
import pandas as pd

import joblib

from config import *

# --------------------------------------------------------
# LOAD DBSCAN DATA
# --------------------------------------------------------

def load_dbscan():

    return pd.read_csv(DBSCAN_OUTPUT)

# --------------------------------------------------------
# LOAD SCENARIO
# --------------------------------------------------------



def load_scenario():

    return pd.read_csv(BN_SCENARIO)

# --------------------------------------------------------
# LOAD MODEL EVALUATION
# --------------------------------------------------------


def load_evaluation():

    return pd.read_csv(BN_EVALUATION)

# --------------------------------------------------------
# LOAD DECISION REPORT
# --------------------------------------------------------



def load_decision():

    return pd.read_csv(DECISION_REPORT)

# --------------------------------------------------------
# LOAD BAYESIAN MODEL
# --------------------------------------------------------


def load_model():

    model = joblib.load(BAYESIAN_MODEL)

    return model

# --------------------------------------------------------
# KPI
# --------------------------------------------------------

def get_kpi(df):

    total_households = len(df)

    total_clusters = df["Cluster_ID"].nunique()-1

    average_risk = round(df["RiskScore"].mean(),2)

    high_risk = len(df[df["RiskClass"]=="High"])

    return (

        total_households,

        total_clusters,

        average_risk,

        high_risk

    )

# --------------------------------------------------------
# RISK DISTRIBUTION
# --------------------------------------------------------

def risk_distribution(df):

    return df["RiskClass"].value_counts()

# --------------------------------------------------------
# CLUSTER DISTRIBUTION
# --------------------------------------------------------

def cluster_distribution(df):

    return df["Cluster_ID"].value_counts()

# --------------------------------------------------------
# AVERAGE RISK PER CLUSTER
# --------------------------------------------------------

def cluster_risk(df):

    return (

        df.groupby("Cluster_ID")

        ["RiskScore"]

        .mean()

        .reset_index()

    )

# --------------------------------------------------------
# HIGH RISK HOUSEHOLDS
# --------------------------------------------------------

def high_risk(df):

    return df[df["RiskClass"]=="High"]

# --------------------------------------------------------
# DECISION SUMMARY
# --------------------------------------------------------

def decision_summary(df):

    return (

        df.groupby("Cluster_ID")

        .agg(

            Households=("Cluster_ID","count"),

            Average_Risk=("RiskScore","mean")

        )

        .reset_index()

    )
    
# ==========================================================
# BN + SYSTEM DYNAMICS DASHBOARD
# ==========================================================
def load_bn_sd_dashboard():

    dashboard_master = pd.read_csv(DASHBOARD_MASTER)
    final_dt = pd.read_csv(FINAL_DIGITAL_TWIN)
    integrated = pd.read_csv(BN_SD_INTEGRATED)
    synchronized = pd.read_csv(BN_SD_SYNCHRONIZED)
    dynamic = pd.read_csv(DYNAMIC_DIGITAL_TWIN)
    future = pd.read_csv(FUTURE_RISK)
    resource = pd.read_csv(RESOURCE_ALLOCATION)
    scenario = pd.read_csv(SCENARIO_COMPARISON)
    village = pd.read_csv(VILLAGE_FUTURE_RISK)
    validation = pd.read_csv(PHASE7_VALIDATION)
    expected = pd.read_csv(EXPECTED_OUTCOME)

    # ---------------- KPI ---------------- #

    total_households = len(final_dt)

    avg_risk = round(
        final_dt["RiskScore"].mean(),2
    ) if "RiskScore" in final_dt.columns else 0

    avg_health = round(
        final_dt["Twin_Health_Score"].mean(),2
    ) if "Twin_Health_Score" in final_dt.columns else 0

    high_risk = (
        final_dt["RiskClass"]=="High"
    ).sum() if "RiskClass" in final_dt.columns else 0

    medium_risk = (
        final_dt["RiskClass"]=="Medium"
    ).sum() if "RiskClass" in final_dt.columns else 0

    low_risk = (
        final_dt["RiskClass"]=="Low"
    ).sum() if "RiskClass" in final_dt.columns else 0

    # ---------------- Risk Distribution ---------------- #

    if "RiskClass" in final_dt.columns:
        risk_distribution = final_dt["RiskClass"].value_counts().to_dict()
    else:
        risk_distribution = {}

    # ---------------- Future Risk ---------------- #

    if "Future_RiskClass" in final_dt.columns:
        future_risk = final_dt["Future_RiskClass"].value_counts().to_dict()
    else:
        future_risk = {}

    # ---------------- Scenario ---------------- #

    if "Final_Priority" in final_dt.columns:
        scenario_chart = final_dt["Final_Priority"].value_counts().to_dict()
    else:
        scenario_chart = {}

    # ---------------- Resource ---------------- #

    resource_col = None

    for col in [
        "Intervention_Priority",
        "Final_Priority",
        "Priority"
    ]:
        if col in resource.columns:
            resource_col = col
            break

    if resource_col:
        resource_chart = resource[resource_col].value_counts().to_dict()
    else:
        resource_chart = {}

    # ---------------- Monitoring ---------------- #

    monitor_col = None

    for col in [
        "Monitoring_Frequency",
        "Monitoring",
        "Frequency"
    ]:
        if col in resource.columns:
            monitor_col = col
            break

    if monitor_col:
        monitoring_chart = resource[monitor_col].value_counts().to_dict()
    else:
        monitoring_chart = {}

    # ---------------- Intervention ---------------- #

    intervention_chart = resource_chart

    # ---------------- Validation ---------------- #

    if "Prediction_Accuracy" in validation.columns:
        validation_accuracy = round(
            validation["Prediction_Accuracy"].mean(),
            2
        )
    else:
        validation_accuracy = 0

    return {

        "dashboard_master": dashboard_master.to_dict("records"),

        "final_dt": final_dt.to_dict("records"),

        "integrated": integrated.to_dict("records"),

        "synchronized": synchronized.to_dict("records"),

        "dynamic": dynamic.to_dict("records"),

        "future": future.to_dict("records"),

        "resource": resource.to_dict("records"),

        "scenario": scenario.to_dict("records"),

        "village": village.to_dict("records"),

        "expected": expected.to_dict("records"),

        "total_households": total_households,

        "avg_risk": avg_risk,

        "avg_health": avg_health,

        "high_risk": high_risk,

        "medium_risk": medium_risk,

        "low_risk": low_risk,

        "validation_accuracy": validation_accuracy,

        "risk_distribution": risk_distribution,

        "future_risk": future_risk,

        "scenario_chart": scenario_chart,

        "resource_chart": resource_chart,

        "monitoring_chart": monitoring_chart,

        "intervention_chart": intervention_chart,

        "architecture_image": BN_SD_ARCHITECTURE,

        "system_dynamics_image": SYSTEM_DYNAMICS_IMAGE,

        "future_workflow": FUTURE_WORKFLOW,

        "digital_twin_architecture": DIGITAL_TWIN_ARCHITECTURE,

        "risk_distribution_image": RISK_DISTRIBUTION,

        "future_risk_image": FUTURE_RISK_DISTRIBUTION,

        "intervention_priority": INTERVENTION_PRIORITY,

        "monitoring_frequency": MONITORING_FREQUENCY,

        "risk_comparison": RISK_COMPARISON,

        "health_index": HEALTH_INDEX
    }