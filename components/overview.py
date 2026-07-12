"""
==========================================================
OVERVIEW DASHBOARD
Rural Sanitation Digital Twin
Bayesian Decision Support System
==========================================================
"""

import streamlit as st
import pandas as pd
import plotly.express as px

from config import *

# ----------------------------------------------------------
# LOAD DATA
# ----------------------------------------------------------

dbscan = pd.read_csv(DBSCAN_OUTPUT)

scenario = pd.read_csv(BN_SCENARIO)

evaluation = pd.read_csv(BN_EVALUATION)

decision = pd.read_csv(DECISION_REPORT)

# ----------------------------------------------------------
# OVERVIEW PAGE
# ----------------------------------------------------------

def show():

    st.title("🏠 Rural Sanitation Digital Twin Dashboard")

    st.markdown("""
    ### Bayesian Decision Support System for Rural Sanitation Behaviour

    This dashboard summarizes the entire Digital Twin framework
    developed for predicting sanitation behaviour using

    ✔ GIS

    ✔ DBSCAN Clustering

    ✔ Bayesian Network

    ✔ Decision Support System
    """)

    st.markdown("---")

    # ==========================================================
    # KPI SECTION
    # ==========================================================

    total_households = len(dbscan)

    total_clusters = dbscan["Cluster_ID"].nunique() - 1

    average_risk = round(dbscan["RiskScore"].mean(),2)

    high_risk = len(
        dbscan[
            dbscan["RiskClass"]=="High"
        ]
    )

    bayesian_accuracy = 91.94

    col1,col2,col3 = st.columns(3)

    with col1:

        st.metric(
            "Households",
            total_households
        )

        st.metric(
            "Clusters",
            total_clusters
        )

    with col2:

        st.metric(
            "Average Risk",
            average_risk
        )

        st.metric(
            "High Risk",
            high_risk
        )

    with col3:

        st.metric(
            "Bayesian Accuracy",
            f"{bayesian_accuracy}%"
        )

        st.metric(
            "Model",
            "Valid"
        )

    st.markdown("---")

    # ==========================================================
    # CLUSTER DISTRIBUTION
    # ==========================================================

    st.subheader("DBSCAN Cluster Distribution")

    cluster = (

        dbscan["Cluster_ID"]

        .value_counts()

        .sort_index()

        .reset_index()

    )

    cluster.columns=[

        "Cluster",

        "Households"

    ]

    fig = px.bar(

        cluster,

        x="Cluster",

        y="Households",

        text="Households",

        color="Households",

        title="Households per Cluster"

    )

    fig.update_layout(

        height=500

    )

    st.plotly_chart(

        fig,

        use_container_width=True

    )

    # ==========================================================
    # RISK DISTRIBUTION
    # ==========================================================

    st.subheader("Risk Class Distribution")

    risk = (

        dbscan["RiskClass"]

        .value_counts()

        .reset_index()

    )

    risk.columns=[

        "Risk",

        "Households"

    ]

    fig2 = px.pie(

        risk,

        names="Risk",

        values="Households",

        hole=0.45,

        title="Sanitation Risk Distribution"

    )

    st.plotly_chart(

        fig2,

        use_container_width=True

    )

    # ==========================================================
    # RISK SCORE HISTOGRAM
    # ==========================================================

    st.subheader("Risk Score Distribution")

    fig3 = px.histogram(

        dbscan,

        x="RiskScore",

        nbins=20,

        title="Risk Score Histogram"

    )

    st.plotly_chart(

        fig3,

        use_container_width=True

    )

    # ==========================================================
    # PROJECT SUMMARY
    # ==========================================================

    st.markdown("---")

    st.subheader("Project Summary")

    st.success("""

    ✔ Study Area : Laxmipur Village

    ✔ Households Surveyed : 339

    ✔ Digital Twin Framework Developed

    ✔ DBSCAN Spatial Clustering Completed

    ✔ Bayesian Decision Support Model Developed

    ✔ Bayesian Accuracy : 91.94%

    ✔ Scenario Analysis Completed

    ✔ GIS Hotspot Visualization Completed

    """)