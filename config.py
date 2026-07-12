"""
=========================================================
CONFIGURATION FILE
Rural Sanitation Digital Twin Dashboard
=========================================================
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# =========================================================
# LOAD ENVIRONMENT VARIABLES
# =========================================================

load_dotenv()

# =========================================================
# PROJECT ROOT
# =========================================================

ROOT = Path(__file__).resolve().parent

# =========================================================
# MAIN FOLDERS
# =========================================================

DATA_FOLDER = ROOT / "data" / "processed"

MODEL_FOLDER = ROOT / "models"

IMAGE_FOLDER = ROOT / "images"

UPLOAD_FOLDER = ROOT / "uploads"

MAP_FOLDER = ROOT / "map"

TEMPLATE_FOLDER = ROOT / "templates"

STATIC_FOLDER = ROOT / "static"

CSS_FOLDER = STATIC_FOLDER / "assets" / "css"

DATABASE_FOLDER = ROOT / "database"

# Automatically create folders if they don't exist

for folder in [
    DATA_FOLDER,
    MODEL_FOLDER,
    IMAGE_FOLDER,
    UPLOAD_FOLDER,
    MAP_FOLDER,
    DATABASE_FOLDER,
]:
    folder.mkdir(parents=True, exist_ok=True)

# =========================================================
# FLASK CONFIGURATION
# =========================================================

class Config:

    SECRET_KEY = os.getenv(
        "SECRET_KEY",
        "SanitationDigitalTwin2026"
    )

    SQLALCHEMY_DATABASE_URI = (
        "sqlite:///" + str(DATABASE_FOLDER / "sanitation.db")
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    UPLOAD_FOLDER = str(UPLOAD_FOLDER)

    MAX_CONTENT_LENGTH = 100 * 1024 * 1024

    SESSION_PERMANENT = False

    SESSION_TYPE = "filesystem"

    REMEMBER_COOKIE_DURATION = 86400

# =========================================================
# DASHBOARD SETTINGS
# =========================================================

PAGE_TITLE = "Rural Sanitation Digital Twin"

PAGE_ICON = "🌍"

LAYOUT = "wide"

# =========================================================
# DASHBOARD COLORS
# =========================================================

PRIMARY = "#1565C0"

SECONDARY = "#2E7D32"

ACCENT = "#26A69A"

BACKGROUND = "#F4F8FB"

CARD = "#FFFFFF"

TEXT = "#1C2833"

SUCCESS = "#2E7D32"

WARNING = "#FB8C00"

DANGER = "#E53935"

INFO = "#1565C0"

# =========================================================
# ALLOWED FILES
# =========================================================

ALLOWED_EXTENSIONS = {
    "csv",
    "xlsx",
    "xls"
}

# =========================================================
# EXISTING DATASETS
# =========================================================

DBSCAN_OUTPUT = DATA_FOLDER / "dbscan_output.csv"

BN_SCENARIO = DATA_FOLDER / "BN_Scenario_Analysis.csv"

BN_EVALUATION = DATA_FOLDER / "Bayesian_Model_Evaluation.csv"

DECISION_REPORT = DATA_FOLDER / "DecisionSupport_Report.csv"

# =========================================================
# BAYESIAN MODEL
# =========================================================

BAYESIAN_MODEL = MODEL_FOLDER / "bayesian_model.pkl"

# =========================================================
# MAP
# =========================================================

DBSCAN_MAP = MAP_FOLDER / "DBSCAN_Hotspots.html"

# =========================================================
# BN + SYSTEM DYNAMICS DATASETS
# =========================================================

DASHBOARD_MASTER = DATA_FOLDER / "Dashboard_Master.csv"

FINAL_DIGITAL_TWIN = DATA_FOLDER / "Final_BN_SD_DigitalTwin.csv"

BN_SD_INTEGRATED = DATA_FOLDER / "BN_SD_Integrated.csv"

BN_SD_SYNCHRONIZED = DATA_FOLDER / "BN_SD_Synchronized.csv"

DYNAMIC_DIGITAL_TWIN = DATA_FOLDER / "Dynamic_Digital_Twin.csv"

FUTURE_RISK = DATA_FOLDER / "Future_Risk_Prediction.csv"

DECISION_SUPPORT = DATA_FOLDER / "Integrated_Decision_Support.csv"

RESOURCE_ALLOCATION = DATA_FOLDER / "Resource_Allocation.csv"

SCENARIO_COMPARISON = DATA_FOLDER / "Scenario_Comparison.csv"

VILLAGE_FUTURE_RISK = DATA_FOLDER / "Village_Future_Risk.csv"

PHASE7_VALIDATION = DATA_FOLDER / "Phase7_Final_Validation.csv"

EXPECTED_OUTCOME = DATA_FOLDER / "Expected_Outcome_Report.csv"

# =========================================================
# BN + SYSTEM DYNAMICS IMAGES
# =========================================================

BN_SD_ARCHITECTURE = IMAGE_FOLDER / "BN_SD_Integration.png"

SYSTEM_DYNAMICS_IMAGE = IMAGE_FOLDER / "System_Dynamics_Diagram.png"

FUTURE_WORKFLOW = IMAGE_FOLDER / "Future_Prediction_Workflow.png"

DIGITAL_TWIN_ARCHITECTURE = IMAGE_FOLDER / "Complete_Digital_Twin_Architecture.png"

RISK_DISTRIBUTION = IMAGE_FOLDER / "Risk_Distribution.png"

FUTURE_RISK_DISTRIBUTION = IMAGE_FOLDER / "Future_Risk_Distribution.png"

INTERVENTION_PRIORITY = IMAGE_FOLDER / "Intervention_Priority.png"

MONITORING_FREQUENCY = IMAGE_FOLDER / "Monitoring_Frequency.png"

RISK_COMPARISON = IMAGE_FOLDER / "Risk_Comparison.png"

HEALTH_INDEX = IMAGE_FOLDER / "Village_Health_Index.png"

# =========================================================
# TEMPLATE
# =========================================================

BN_SD_HTML = TEMPLATE_FOLDER / "researcher" / "bn_sd_integration.html"

# =========================================================
# CSS
# =========================================================

STYLE_CSS = CSS_FOLDER / "style.css"

# =========================================================
# HELPER FUNCTION
# =========================================================

def file_exists(path):
    """
    Returns True if file exists, else False.
    """
    return Path(path).exists()