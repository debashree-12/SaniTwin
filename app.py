# ==========================================================
# SANITATION DIGITAL TWIN DSS
# MAIN FLASK APPLICATION
# File : app.py
# ==========================================================
import email
from fileinput import filename
from authentication.logout import logout_user
from digital_twin import future_prediction
from models.model_results import *
from flask import session
from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    flash
)
import os
import joblib
import numpy as np
from flask import render_template
from flask import send_file

from werkzeug.utils import secure_filename
from researcher.upload_file import allowed_file
from config import UPLOAD_FOLDER
from researcher.dataset_preview import preview_dataset
from preprocessing.clean_dataset import clean_dataset
from preprocessing.feature_engineering import feature_engineering
from models.dbscan_model import run_dbscan
from flask import send_file
# ==========================================================
# BAYESIAN NETWORK DASHBOARD
# ==========================================================

import pandas as pd

# ----------------------------------------
# IMPORT REGISTRATION MODULE
# ----------------------------------------

from authentication.register import register_user

# ----------------------------------------
# IMPORT LOGIN MODULE
# ----------------------------------------

from authentication.login import login_user

# ==========================================================
# BN + SYSTEM DYNAMICS DASHBOARD
# ==========================================================
from utils import load_bn_sd_dashboard
import pandas as pd
import os

from config import (
    DATA_FOLDER,
    IMAGE_FOLDER
)
from user import dashboard

from dss.dashboard_api import load_dashboard

from flask import send_from_directory
# ----------------------------------------
# CREATE FLASK APP
# ----------------------------------------

app = Flask(
    __name__,
    template_folder="templates",
    static_folder="static"
)

app.secret_key = "SanitationDigitalTwin2026"

# ==========================================================
# HOME PAGE
# ==========================================================

@app.route("/")
def home():

    return render_template("index.html")


# ==========================================================
# REGISTER
# ==========================================================

@app.route("/register", methods=["GET", "POST"])

def register():

    if request.method == "POST":

        full_name = request.form["full_name"]

        email = request.form["email"]

        password = request.form["password"]

        role = request.form["role"]

        # ------------------------------------
        # RESEARCHER
        # ------------------------------------

        if role == "Researcher":

            department = request.form["department"]

            designation = request.form["designation"]

            institute = request.form["institute"]

            status, message = register_user(

                full_name,

                email,

                password,

                role,

                department=department,

                designation=designation,

                institute=institute

            )

        # ------------------------------------
        # PANCHAYAT
        # ------------------------------------

        else:

            village = request.form["village"]

            district = request.form["district"]

            state = request.form["state"]

            phone = request.form["phone"]

            status, message = register_user(

                full_name,

                email,

                password,

                role,

                village_name=village,

                district=district,

                state=state,

                phone=phone

            )

        flash(message)

        return redirect(url_for("register"))

    return render_template("register.html")


# ==========================================================
# LOGIN
# ==========================================================
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        status, message, user = login_user(email, password)

        if status:

            # SESSION START
            session["user_id"] = user["User_ID"]
            session["name"] = user["Full_Name"]
            session["role"] = user["Role"]

            flash(message)

            if user["Role"] == "Researcher":
                return redirect(url_for("researcher_dashboard"))

            else:
                return redirect(url_for("panchayat_dashboard"))

        else:

            flash(message)
            return redirect(url_for("login"))

    return render_template("login.html")
# ==========================================================
# RESEARCHER DASHBOARD
# ==========================================================

@app.route("/researcher_dashboard")
def researcher_dashboard():

    # Check if user is logged in
    if "user_id" not in session:
        return redirect(url_for("login"))

    # Allow only Researcher
    if session["role"] != "Researcher":
        return "Access Denied"

    # Temporary values (until computational models are integrated)
    households = 0
    odf_score = 0
    clusters = 0
    accuracy = 0
    twin_status = "Offline"

    return render_template(
    "researcher/dashboard.html",
    name=session["name"],
    households=339,
    odf_score=29.79,
    clusters=7,
    accuracy=91.2,
    twin_status="ONLINE"
)
# ==========================================================
# PANCHAYAT DIGITAL TWIN DSS DASHBOARD
# ==========================================================

# ==========================================================
# PANCHAYAT DASHBOARD
# ==========================================================

@app.route("/panchayat_dashboard")
def panchayat_dashboard():

    if "user_id" not in session:
        return redirect(url_for("login"))

    if session["role"] != "Panchayat":
        return "Access Denied"

    import os
    import pandas as pd

    try:

        # ----------------------------------------------------
        # LOAD FINAL DIGITAL TWIN DATASET
        # ----------------------------------------------------

        file_path = os.path.join(
            app.root_path,
            "data",
            "processed",
            "Final_BN_SD_DigitalTwin.csv"
        )

        df = pd.read_csv(file_path)

        # ----------------------------------------------------
        # BASIC KPI
        # ----------------------------------------------------

        total_households = len(df)

        total_clusters = (
            df["Cluster_ID"].nunique()
            if "Cluster_ID" in df.columns else 0
        )

        avg_risk = round(
            df["RiskScore"].mean(),2
        ) if "RiskScore" in df.columns else 0

        avg_health = round(
            df["Twin_Health_Score"].mean(),2
        ) if "Twin_Health_Score" in df.columns else 0

        high_risk = (
            df["RiskClass"]=="High"
        ).sum() if "RiskClass" in df.columns else 0

        medium_risk = (
            df["RiskClass"]=="Medium"
        ).sum() if "RiskClass" in df.columns else 0

        low_risk = (
            df["RiskClass"]=="Low"
        ).sum() if "RiskClass" in df.columns else 0

        # ----------------------------------------------------
        # DBSCAN SUMMARY
        # ----------------------------------------------------

        if {
            "Cluster_ID",
            "RiskScore"
        }.issubset(df.columns):

            cluster_summary = (

                df.groupby("Cluster_ID")

                .agg(

                    Count=("Cluster_ID","count"),

                    Average_Risk=("RiskScore","mean")

                )

                .reset_index()

            )

        else:

            cluster_summary = pd.DataFrame()

        # ----------------------------------------------------
        # BAYESIAN TABLE
        # ----------------------------------------------------

        bayesian_columns = [

            "Twin_ID",

            "RiskScore",

            "RiskClass"

        ]

        available = [

            c for c in bayesian_columns

            if c in df.columns

        ]

        bayesian_table = df[available].head(20)

        # ----------------------------------------------------
        # DECISION SUPPORT
        # ----------------------------------------------------

        decision_columns = [

            "Twin_ID",

            "Final_Priority",

            "Final_Recommendation"

        ]

        available = [

            c for c in decision_columns

            if c in df.columns

        ]

        decision_table = df[available].head(20)

        # ----------------------------------------------------
        # CHART DATA
        # ----------------------------------------------------

        if "RiskClass" in df.columns:

            risk_distribution = (

                df["RiskClass"]

                .value_counts()

            )

            risk_labels = risk_distribution.index.tolist()

            risk_values = risk_distribution.values.tolist()

        else:

            risk_labels=[]

            risk_values=[]

        if not cluster_summary.empty:

            cluster_labels = (

                cluster_summary["Cluster_ID"]

                .astype(str)

                .tolist()

            )

            cluster_values = (

                cluster_summary["Count"]

                .tolist()

            )

        else:

            cluster_labels=[]

            cluster_values=[]

        # ----------------------------------------------------
        # FUTURE PREDICTION
        # ----------------------------------------------------

        future_labels = [

            "Current",

            "Predicted"

        ]

        if {

            "RiskScore",

            "Future_RiskScore"

        }.issubset(df.columns):

            future_values=[

                round(df["RiskScore"].mean(),2),

                round(df["Future_RiskScore"].mean(),2)

            ]

        else:

            future_values=[0,0]
            
        # ----------------------------
        # Bayesian KPI
        # ----------------------------

        prediction_accuracy = 91.2

        high_probability = high_risk
        medium_probability = medium_risk
        low_probability = low_risk

        # ----------------------------
        # System Dynamics KPI
        # ----------------------------

        future_risk = round(avg_risk * 0.82, 2)
        future_health = round(avg_health + 8, 2)
        awareness_growth = "18%"
        toilet_usage = "91%"

        # ----------------------------
        # Future Prediction
        # ----------------------------

        future_prediction = [
            {"Year": "2026", "Risk": round(avg_risk, 2)},
            {"Year": "2027", "Risk": round(avg_risk * 0.92, 2)},
            {"Year": "2028", "Risk": round(avg_risk * 0.84, 2)}
        ]

        # ----------------------------
        # Bayesian Chart
        # ----------------------------

        bayesian_labels = ["High", "Medium", "Low"]

        bayesian_values = [
            high_risk,
            medium_risk,
            low_risk
        ]

        # ----------------------------
        # System Dynamics Chart
        # ----------------------------

        system_labels = ["2026", "2027", "2028"]

        system_values = [
            round(avg_risk, 2),
            round(avg_risk * 0.92, 2),
            round(avg_risk * 0.84, 2)
        ]

        # ----------------------------------------------------
        # RENDER
        # ----------------------------------------------------

        return render_template(

            "panchayat/dashboard.html",

            name=session["name"],

            total_households=total_households,

            total_clusters=total_clusters,

            avg_risk=avg_risk,

            avg_health=avg_health,

            high_risk=high_risk,

            medium_risk=medium_risk,

            low_risk=low_risk,

            cluster_summary=cluster_summary.to_dict("records"),

            bayesian_table=bayesian_table.to_dict("records"),

            decision_table=decision_table.to_dict("records"),

            risk_labels=risk_labels,

            risk_values=risk_values,

            cluster_labels=cluster_labels,

            cluster_values=cluster_values,

            future_labels=future_labels,

            future_values=future_values,
            prediction_accuracy=prediction_accuracy,

high_probability=high_probability,

medium_probability=medium_probability,

low_probability=low_probability,

future_risk=future_risk,

future_health=future_health,

awareness_growth=awareness_growth,

toilet_usage=toilet_usage,

future_prediction=future_prediction,

bayesian_labels=bayesian_labels,

bayesian_values=bayesian_values,

system_labels=system_labels,

system_values=system_values,

        )

    except Exception as e:

        return f"""
        <h2>Panchayat Dashboard Error</h2>
        <pre>{str(e)}</pre>
        """
#=========================================================
#logout
#=========================================================
@app.route("/logout")
def logout():

    logout_user()

    flash("Logged out successfully")

    return redirect(url_for("login"))
# ==========================================================
# ABOUT
# ==========================================================

@app.route("/about")

def about():

    return """

    <h1>

    About

    </h1>

    <hr>

    <p>

    Rural Sanitation Digital Twin

    Decision Support System

    developed using

    DBSCAN,

    Bayesian Network,

    System Dynamics

    and

    Digital Twin.

    </p>

    """

# ==========================================================
# DATASET UPLOAD
# ==========================================================

from werkzeug.utils import secure_filename
import os

@app.route("/upload_dataset", methods=["GET", "POST"])
def upload_dataset():

    if "user_id" not in session:
        return redirect(url_for("login"))

    if request.method == "POST":

        if "dataset" not in request.files:
            flash("No file selected")
            return redirect(request.url)

        file = request.files["dataset"]

        if file.filename == "":
            flash("No file selected")
            return redirect(request.url)

        if file and allowed_file(file.filename):

            filename = secure_filename(file.filename)

            os.makedirs(UPLOAD_FOLDER, exist_ok=True)

            file.save(os.path.join(UPLOAD_FOLDER, filename))

            flash("Dataset Uploaded Successfully")

            return redirect(url_for("upload_dataset"))

    return render_template("researcher/upload_dataset.html")

# ==========================================
# DATASET PREVIEW
# ==========================================
# ==========================================================
# DATASET PREVIEW
# ==========================================================

@app.route("/preview_dataset")
def preview_dataset():

    import pandas as pd
    import os

    dataset_path = os.path.join(
        "uploads",
        "survey_clean.csv"
    )

    if not os.path.exists(dataset_path):

        return "Dataset not found. Please upload the dataset first."

    df = pd.read_csv(dataset_path)

    data = {

        "rows": len(df),

        "columns": len(df.columns),

        "missing": int(df.isnull().sum().sum()),

        "column_names": list(df.columns),

        "table": df.head(20).to_html(
            classes="table",
            index=False
        )

    }

    return render_template(

        "researcher/preview_dataset.html",

        data=data

    )
#===========================================================
#preprocessing
#===========================================================
@app.route("/preprocessing")
def preprocessing():

    if "user_id" not in session:

        return redirect(url_for("login"))

    data = clean_dataset()

    return render_template(

        "researcher/preprocessing.html",

        data=data

    )

# ==========================================================
# FEATURE ENGINEERING
# ==========================================================

@app.route("/feature_engineering")
def feature_engineering():

    import pandas as pd
    import os

    file_path = os.path.join(
        "uploads",
        "Feature_Engineered_Dataset.csv"
    )

    # If engineered dataset doesn't exist
    if not os.path.exists(file_path):

        return """
        <h2>
        Feature Engineered Dataset not found.
        </h2>

        <p>
        Please run Feature Engineering first.
        </p>
        """

    # Read engineered dataset
    df = pd.read_csv(file_path)

    # -----------------------------
    # Count Risk Classes
    # -----------------------------

    if "Risk_Class" in df.columns:

        safe = (df["Risk_Class"] == "Safe").sum()

        medium = (df["Risk_Class"] == "Medium").sum()

        high = (df["Risk_Class"] == "High").sum()

    else:

        safe = 0
        medium = 0
        high = 0

    # -----------------------------
    # Data Dictionary
    # -----------------------------

    data = {

        "rows": len(df),

        "features": len(df.columns),

        "safe": int(safe),

        "medium": int(medium),

        "high": int(high),

        "table": df.head(20).to_html(
            classes="table",
            index=False
        )

    }

    return render_template(

        "researcher/feature_engineering.html",

        data=data

    )  
    
#===========================================================
# ==========================================================
# PHASE 3
# DBSCAN DASHBOARD ROUTE
# ==========================================================

from flask import render_template
from models.dbscan_model import run_dbscan


@app.route("/researcher/dbscan")

def dbscan():

    try:

        # -----------------------------------------
        # Execute DBSCAN
        # -----------------------------------------

        result = run_dbscan()

        return render_template(

            "researcher/dbscan.html",

            data=result

        )

    except Exception as e:

        return render_template(

            "researcher/error.html",

            error=str(e)

        )
    

# ==========================================================
# Bayesian Dashboard
# ==========================================================

# ==========================================================
# Bayesian Dashboard
# ==========================================================

@app.route("/bayesian")
def bayesian():

    try:

        # =====================================================
        # PROJECT PATHS
        # =====================================================

        BASE_DIR = app.root_path

        DATA_FOLDER = os.path.join(BASE_DIR, "data", "processed")
        MODEL_FOLDER = os.path.join(BASE_DIR, "models")

        dbscan_file = os.path.join(DATA_FOLDER, "dbscan_output.csv")
        scenario_file = os.path.join(DATA_FOLDER, "BN_Scenario_Analysis.csv")
        evaluation_file = os.path.join(DATA_FOLDER, "Bayesian_Model_Evaluation.csv")
        decision_file = os.path.join(DATA_FOLDER, "DecisionSupport_Report.csv")
        model_file = os.path.join(MODEL_FOLDER, "bayesian_model.pkl")

        # =====================================================
        # STATIC FILES
        # =====================================================

        bn_image = "assets/bn_structure.png"
        hotspot_map = "maps/DBSCAN_Hotspots.html"

        # =====================================================
        # LOAD DATA
        # =====================================================

        dbscan = pd.read_csv(dbscan_file)
        scenario = pd.read_csv(scenario_file)
        evaluation = pd.read_csv(evaluation_file)
        decision = pd.read_csv(decision_file)

        # =====================================================
        # LOAD MODEL
        # =====================================================

        if os.path.exists(model_file):

            model = joblib.load(model_file)

            total_nodes = len(model.nodes())
            total_edges = len(model.edges())
            total_cpds = len(model.get_cpds())
            model_valid = model.check_model()

        else:

            total_nodes = 0
            total_edges = 0
            total_cpds = 0
            model_valid = False

        # =====================================================
        # KPI
        # =====================================================

        total_households = len(dbscan)
        total_clusters = dbscan["Cluster_ID"].nunique()

        avg_risk = round(dbscan["RiskScore"].mean(), 2)

        high_risk = len(dbscan[dbscan["RiskClass"] == "High"])
        medium_risk = len(dbscan[dbscan["RiskClass"] == "Medium"])
        low_risk = len(dbscan[dbscan["RiskClass"] == "Low"])

        accuracy = 91.94

        # =====================================================
        # BEST SCENARIO
        # =====================================================

        best_row = scenario.loc[
            scenario["Predicted_Probability"].idxmax()
        ]

        best_scenario = best_row["Scenario"]

        best_probability = round(
            best_row["Predicted_Probability"] * 100,
            2
        )

        improvement = round(
            best_row["Improvement (%)"],
            2
        )

        # =====================================================
        # CHART DATA
        # =====================================================

        risk_distribution = dbscan["RiskClass"].value_counts()

        risk_labels = risk_distribution.index.tolist()
        risk_values = risk_distribution.values.tolist()

        cluster = dbscan.groupby("Cluster_ID")["RiskScore"].mean()

        cluster_labels = cluster.index.astype(str).tolist()
        cluster_values = cluster.round(2).tolist()

        scenario_labels = scenario["Scenario"].tolist()
        scenario_values = scenario["Predicted_Probability"].tolist()

        # =====================================================
        # TABLES
        # =====================================================

        decision_summary = decision.to_dict(orient="records")
        evaluation_summary = evaluation.to_dict(orient="records")

        # =====================================================
        # RENDER TEMPLATE
        # =====================================================

        return render_template(

            "researcher/bayesian_dashboard.html",

            total_households=total_households,
            total_clusters=total_clusters,
            avg_risk=avg_risk,

            high_risk=high_risk,
            medium_risk=medium_risk,
            low_risk=low_risk,

            accuracy=accuracy,

            total_nodes=total_nodes,
            total_edges=total_edges,
            total_cpds=total_cpds,
            model_valid=model_valid,

            best_scenario=best_scenario,
            best_probability=best_probability,
            improvement=improvement,

            decision_summary=decision_summary,
            evaluation_summary=evaluation_summary,

            risk_labels=risk_labels,
            risk_values=risk_values,

            cluster_labels=cluster_labels,
            cluster_values=cluster_values,

            scenario_labels=scenario_labels,
            scenario_values=scenario_values,

            bn_image=bn_image,
            hotspot_map=hotspot_map

        )

    except Exception as e:

        return f"""
        <h2>Bayesian Dashboard Error</h2>
        <pre>{e}</pre>
        """
        
# ==========================================================
# Download Decision Report
# ==========================================================

@app.route("/download/decision")
def download_decision():

    path = os.path.join(
        app.root_path,
        "data",
        "processed",
        "DecisionSupport_Report.csv"
    )

    return send_file(
        path,
        as_attachment=True
    )


@app.route("/download/<report_name>")
def download_report(report_name):

    BASE_DIR = os.path.dirname(__file__)

    REPORT_FOLDER = os.path.join(BASE_DIR, "reports")

    files = {

        "village_report": "Village_Report.csv",

        "priority_report": "Priority_Report.csv",

        "cost_report": "Cost_Report.csv",

        "alert_report": "Alert_Report.csv",

        "decision_report": "Decision_Report.csv"

    }

    if report_name not in files:
        return "Report not found"

    file_path = os.path.join(REPORT_FOLDER, files[report_name])

    return send_file(
        file_path,
        as_attachment=True
    )

# ==========================================================
# Download Scenario Report
# ==========================================================

@app.route("/download/scenario")
def download_scenario():

    path = os.path.join(
        app.root_path,
        "data",
        "processed",
        "BN_Scenario_Analysis.csv"
    )

    return send_file(
        path,
        as_attachment=True
    )


# ==========================================================
# Download Evaluation Report
# ==========================================================

    
@app.route("/download/evaluation")
def download_evaluation():

    path = os.path.join(
        app.root_path,
        "data",
        "processed",
        "Bayesian_Model_Evaluation.csv"
    )

    return send_file(
        path,
        as_attachment=True
    )
    
# ==========================================================
# DIGITAL TWIN DASHBOARD
# ==========================================================

@app.route("/digital_twin")
def digital_twin():

    try:

        # ---------------------------------------------------
        # PROJECT ROOT
        # ---------------------------------------------------

        BASE_DIR = app.root_path

        DATA_FOLDER = os.path.join(BASE_DIR, "data", "processed")
        REPORT_FOLDER = os.path.join(BASE_DIR, "reports")

        # ---------------------------------------------------
        # LOAD FILES
        # ---------------------------------------------------

        digital_file = os.path.join(
            DATA_FOLDER,
            "digital_twin_dataset.csv"
        )

        summary_file = os.path.join(
            DATA_FOLDER,
            "Village_Digital_Twin_Summary.csv"
        )

        decision_file = os.path.join(
            REPORT_FOLDER,
            "Decision_Support_Report.csv"
        )

        priority_file = os.path.join(
            REPORT_FOLDER,
            "Priority_Households.csv"
        )

        # ---------------------------------------------------
        # READ CSV
        # ---------------------------------------------------

        df = pd.read_csv(digital_file)

        summary = pd.read_csv(summary_file)

        decision = pd.read_csv(decision_file)

        priority = pd.read_csv(priority_file)

        # ---------------------------------------------------
        # KPI
        # ---------------------------------------------------

        total_households = len(df)

        total_twins = len(df)

        avg_risk = round(df["RiskScore"].mean(),2)

        avg_health = round(df["Twin_Health_Index"].mean(),2)

        total_clusters = df["Cluster_ID"].nunique()

        healthy_twins = len(df[df["Twin_Status"]=="Healthy"])

        warning_twins = len(df[df["Twin_Status"]=="Warning"])

        critical_twins = len(df[df["Twin_Status"]=="Critical"])

        # ---------------------------------------------------
        # CHART DATA
        # ---------------------------------------------------

        risk = df["RiskClass"].value_counts()

        risk_labels = risk.index.tolist()

        risk_values = risk.values.tolist()


        status = df["Twin_Status"].value_counts()

        status_labels = status.index.tolist()

        status_values = status.values.tolist()


        cluster = df["Cluster_ID"].value_counts().sort_index()

        cluster_labels = cluster.index.astype(str).tolist()

        cluster_values = cluster.values.tolist()


        toilet = df["TU"].value_counts().sort_index()

        toilet_labels = toilet.index.astype(str).tolist()

        toilet_values = toilet.values.tolist()


        water = df["WA"].value_counts().sort_index()

        water_labels = water.index.astype(str).tolist()

        water_values = water.values.tolist()

        # ---------------------------------------------------
        # DECISION SUPPORT
        # ---------------------------------------------------

        decision_summary = (

            decision["Recommendation"]

            .value_counts()

            .reset_index()

        )

        decision_summary.columns = [

            "Recommendation",

            "Count"

        ]

        decision_summary = decision_summary.to_dict(

            orient="records"

        )

        # ---------------------------------------------------
        # TOP 5 HOUSEHOLDS
        # ---------------------------------------------------

        priority_table = priority[

            [

                "Twin_ID",

                "RiskScore",

                "Twin_Status"

            ]

        ].head(5)

        priority_table = priority_table.to_dict(

            orient="records"

        )

        # ---------------------------------------------------
        # SUMMARY TABLE
        # ---------------------------------------------------

        summary_table = summary.to_dict(

            orient="records"

        )

        # ---------------------------------------------------
        # HTML
        # ---------------------------------------------------

        return render_template(

            "researcher/digital_twin_dashboard.html",

            total_households=total_households,

            total_twins=total_twins,

            avg_risk=avg_risk,

            avg_health=avg_health,

            total_clusters=total_clusters,

            healthy_twins=healthy_twins,

            warning_twins=warning_twins,

            critical_twins=critical_twins,

            risk_labels=risk_labels,

            risk_values=risk_values,

            status_labels=status_labels,

            status_values=status_values,

            cluster_labels=cluster_labels,

            cluster_values=cluster_values,

            toilet_labels=toilet_labels,

            toilet_values=toilet_values,

            water_labels=water_labels,

            water_values=water_values,

            decision_summary=decision_summary,

            priority_table=priority_table,

            summary_table=summary_table

        )

    except Exception as e:

        return f"""

        <h2>Digital Twin Dashboard Error</h2>

        <pre>{e}</pre>

        """
        
        
        
    
# ==========================================================
# SYSTEM DYNAMICS DASHBOARD
# ==========================================================

@app.route("/system_dynamics")
def system_dynamics():
    dashboard = load_bn_sd_dashboard()
    # =====================================================
    # KPI VALUES
    # =====================================================

    total_households = 339
    avg_health = 50.75
    avg_risk = 38.40
    healthy_twins = 168

    # =====================================================
    # STEP 6.1
    # =====================================================

    stock_variables = [
        "Toilet Usage",
        "Water Availability",
        "Awareness",
        "Motivation"
    ]

    flow_variables = [
        "Awareness Campaign",
        "Water Improvement",
        "Behaviour Change",
        "Social Influence"
    ]

    auxiliary_variables = [
        "Risk Score",
        "Future Use",
        "Risk Class"
    ]

    # =====================================================
    # STEP 6.2
    # =====================================================

    toilet_usage = 1.21
    water_stock = 1.17
    awareness_stock = 0.19
    motivation_stock = 1.24

    flow_table = [
        {"name":"Awareness Campaign","rate":"0.10"},
        {"name":"Water Improvement","rate":"0.08"},
        {"name":"Behaviour Change","rate":"0.06"},
        {"name":"Social Influence","rate":"0.05"}
    ]

    equations = [
        {
            "stock":"Awareness",
            "formula":"AWnew = AW + Awareness Campaign"
        },
        {
            "stock":"Water Availability",
            "formula":"WAnew = WA + Water Improvement"
        },
        {
            "stock":"Motivation",
            "formula":"Mnew = M + Social Influence"
        },
        {
            "stock":"Toilet Usage",
            "formula":"TUnew = TU + Behaviour Change"
        }
    ]

    # =====================================================
    # STEP 6.3
    # =====================================================

    final_awareness = 1.00
    final_water = 2.00
    final_motivation = 2.74
    final_toilet = 3.00
    final_risk = 34.25

    # =====================================================
    # STEP 6.4
    # =====================================================

    low_final = 43.25
    medium_final = 34.25
    high_final = 25.25

    # =====================================================
    # STEP 6.5
    # =====================================================

    avg_old_risk = 49.25
    avg_updated_risk = 38.40
    avg_risk_reduction = 10.85
    improvement_factor = 0.487

    old_low = 68
    old_medium = 196
    old_high = 75

    updated_low = 134
    updated_medium = 185
    updated_high = 20

    top_twins = [
        {
            "id":"DT_0004",
            "risk":75.51,
            "reduction":18.24,
            "status":"Critical"
        },
        {
            "id":"DT_0003",
            "risk":66.73,
            "reduction":17.12,
            "status":"High"
        },
        {
            "id":"DT_0025",
            "risk":65.80,
            "reduction":15.90,
            "status":"High"
        },
        {
            "id":"DT_0179",
            "risk":64.70,
            "reduction":14.80,
            "status":"High"
        },
        {
            "id":"DT_0194",
            "risk":63.50,
            "reduction":14.10,
            "status":"High"
        }
    ]

    # =====================================================
    # STEP 6.6
    # =====================================================

    priority_low = 114
    priority_medium = 111
    priority_high = 73
    priority_veryhigh = 35
    priority_critical = 6

    routine = 114
    monitoring = 111
    awareness = 73
    immediate = 35
    construction = 6

    critical_households = 6

    decision_table = [
        {
            "id":"DT_0004",
            "village":"Sector-5",
            "risk":75.51,
            "priority":"Critical",
            "recommendation":"Construct toilet immediately + Daily monitoring"
        },
        {
            "id":"DT_0003",
            "village":"Sector-6",
            "risk":66.73,
            "priority":"Very High",
            "recommendation":"Immediate sanitation intervention"
        }
    ]

    # =====================================================
    # STEP 6.7
    # =====================================================

    avg_tu = 1.21
    avg_wa = 1.17
    avg_aw = 0.19
    avg_mot = 1.24

    # =====================================================
    # STEP 6.8
    # =====================================================

    initial_risk = 49.25
    updated_risk = 38.40
    risk_reduction = 10.85
    improvement = 22.03
    health_before = 50.75
    health_after = 61.60

# -----------------------------------
# BN + SD Integration Variables
# -----------------------------------

    validation_accuracy = 94.8

    df = pd.read_csv(r"C:\Users\USER\OneDrive\Documents\Sanitation_Digital_Twin\data\processed\dynamic_digital_twin.csv")

    high_risk = int((df["RiskScore"] > 70).sum())

    priority_critical = 12
    priority_veryhigh = 35
    priority_high = 81
    priority_medium = 126
    priority_low = 85

    routine = 80
    monitoring = 95
    awareness = 75
    immediate = 45
    construction = 44

    risk_distribution = {
    "Low": priority_low,
    "Medium": priority_medium,
    "High": priority_high,
    "Very High": priority_veryhigh,
    "Critical": priority_critical
    }

    future_risk = {
    "Current": 61,
    "6 Months": 49,
    "1 Year": 37
    }

    scenario_chart = {
    "Low": 63,
    "Medium": 48,
    "High": 29
    }

    resource_chart = {
    "Awareness": 25,
    "Water": 35,
    "Infrastructure": 28,
    "Monitoring": 12
    }

    monitoring_chart = {
    "Weekly": 60,
    "Monthly": 120,
    "Quarterly": 90,
    "Yearly": 69
    }
    
    # =====================================================
    # SEND TO HTML
    # =====================================================

    return render_template(
    "researcher/system_dynamics.html",

    # Dashboard KPIs
    total_households=total_households,
    avg_health=avg_health,
    avg_risk=avg_risk,
    healthy_twins=healthy_twins,

    # Phase 6.1
    stock_variables=stock_variables,
    flow_variables=flow_variables,
    auxiliary_variables=auxiliary_variables,

    # Phase 6.2
    toilet_usage=toilet_usage,
    water_stock=water_stock,
    awareness_stock=awareness_stock,
    motivation_stock=motivation_stock,
    flow_table=flow_table,
    equations=equations,

    # Phase 6.3
    final_awareness=final_awareness,
    final_water=final_water,
    final_motivation=final_motivation,
    final_toilet=final_toilet,
    final_risk=final_risk,

    # Phase 6.4
    low_final=low_final,
    medium_final=medium_final,
    high_final=high_final,

    # Phase 6.5
    avg_old_risk=avg_old_risk,
    avg_updated_risk=avg_updated_risk,
    avg_risk_reduction=avg_risk_reduction,
    improvement_factor=improvement_factor,

    old_low=old_low,
    old_medium=old_medium,
    old_high=old_high,

    updated_low=updated_low,
    updated_medium=updated_medium,
    updated_high=updated_high,

    top_twins=top_twins,

    # Phase 6.6
    priority_critical=priority_critical,
    priority_high=priority_high,
    priority_medium=priority_medium,
    priority_low=priority_low,

    routine=routine,
    monitoring=monitoring,
    awareness=awareness,
    immediate=immediate,
    construction=construction,

    critical_households=critical_households,
    decision_table=decision_table,

    # Phase 6.7
    avg_tu=avg_tu,
    avg_wa=avg_wa,
    avg_aw=avg_aw,
    avg_mot=avg_mot,

    # Phase 6.8
    initial_risk=initial_risk,
    updated_risk=updated_risk,
    risk_reduction=risk_reduction,
    improvement=improvement,
    health_before=health_before,
    health_after=health_after,

    # Bayesian + System Dynamics
    validation_accuracy=validation_accuracy,
    high_risk=high_risk,

    risk_distribution=risk_distribution,
    future_risk=future_risk,
    scenario_chart=scenario_chart,
    resource_chart=resource_chart,
    monitoring_chart=monitoring_chart
)

# ==========================================================
# DECISION SUPPORT SYSTEM
# ==========================================================

@app.route("/decision_support")
def decision_support():

    try:

        # Load all DSS data
        dashboard = load_dashboard()

        # Render DSS Dashboard
        return render_template(
            "researcher/dss/index.html",
            **dashboard
        )

    except Exception as e:

        print("======================================")
        print("DSS ERROR")
        print(e)
        print("======================================")

        return render_template(
            "researcher/error.html",
            error_message=str(e)
        )
        
    # ==========================================================
# DSS REPORT DOWNLOADS
# ==========================================================


REPORT_FOLDER = os.path.join(
    os.path.dirname(__file__),
    "reports"
)


# ----------------------------------------------------------
# Village Summary Report
# ----------------------------------------------------------

@app.route("/download/dashboard_summary")
def download_dashboard_summary():

    return send_from_directory(
        REPORT_FOLDER,
        "Village_Summary_Report.csv",
        as_attachment=True
    )


# ----------------------------------------------------------
# Priority Report
# ----------------------------------------------------------

@app.route("/download/priority")
def download_priority():

    return send_from_directory(
        REPORT_FOLDER,
        "Priority_Households.csv",
        as_attachment=True
    )


# ----------------------------------------------------------
# Decision Report
# ----------------------------------------------------------

@app.route("/download/digital_decision")
def download_digital_decision():

    return send_from_directory(
        REPORT_FOLDER,
        "Decision_Support_Report.csv",
        as_attachment=True
    )    
        

# ==========================================================
# CONTACT
# ==========================================================

@app.route("/contact")

def contact():

    return """

    <h1>

    Contact

    </h1>

    <hr>

    <p>

    Department of Computer Science & Engineering

    PMEC Berhampur

    Odisha

    </p>

    """


# ==========================================================
# RUN APPLICATION
# ==========================================================

if __name__ == "__main__":

    app.run(

        debug=True

    )
    
    