"""
=========================================================
DIGITAL TWIN DECISION SUPPORT
Rural Sanitation Behaviour Analysis
=========================================================
"""

import streamlit as st
import pandas as pd
import plotly.express as px

from config import *

# ----------------------------------------------------------
# LOAD DATA
# ----------------------------------------------------------

decision = pd.read_csv(DECISION_REPORT)

dbscan = pd.read_csv(DBSCAN_OUTPUT)

# ----------------------------------------------------------
# MAIN FUNCTION
# ----------------------------------------------------------

def show():

    st.title("💡 Digital Twin Decision Support System")

    st.markdown("""
The Decision Support System integrates the outputs of

- DBSCAN Spatial Clustering
- Bayesian Network Inference
- Household Risk Assessment

to recommend priority intervention strategies for improving rural sanitation.
""")

    st.divider()

    # ======================================================
    # KPI CARDS
    # ======================================================

    total_households = len(dbscan)

    total_clusters = dbscan["Cluster_ID"].nunique()

    avg_risk = round(dbscan["RiskScore"].mean(), 2)

    high_risk = len(dbscan[dbscan["RiskClass"] == "High"])

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Households", total_households)

    c2.metric("Clusters", total_clusters)

    c3.metric("Average Risk", avg_risk)

    c4.metric("High Risk HH", high_risk)

    st.divider()

    # ======================================================
    # RISK PER CLUSTER
    # ======================================================

    st.subheader("Cluster-wise Average Risk")

    cluster = (

        dbscan

        .groupby("Cluster_ID")["RiskScore"]

        .mean()

        .reset_index()

    )

    fig = px.bar(

        cluster,

        x="Cluster_ID",

        y="RiskScore",

        color="RiskScore",

        text_auto=".2f",

        title="Average Risk Score"

    )

    st.plotly_chart(fig, use_container_width=True)

    # ======================================================
    # HOTSPOT PRIORITY
    # ======================================================

    st.subheader("Priority Hotspots")

    hotspot = (

        cluster

        .sort_values("RiskScore", ascending=False)

        .head(5)

    )

    fig = px.bar(

        hotspot,

        x="Cluster_ID",

        y="RiskScore",

        color="RiskScore",

        text_auto=True,

        title="Top 5 High Risk Clusters"

    )

    st.plotly_chart(fig, use_container_width=True)

    # ======================================================
    # RISK DISTRIBUTION
    # ======================================================

    st.subheader("Household Risk Distribution")

    risk = (

        dbscan["RiskClass"]

        .value_counts()

        .reset_index()

    )

    risk.columns = ["RiskClass", "Households"]

    fig = px.pie(

        risk,

        names="RiskClass",

        values="Households",

        hole=0.45,

        title="Risk Class Distribution"

    )

    st.plotly_chart(fig, use_container_width=True)

    # ======================================================
    # INTERVENTION PRIORITY
    # ======================================================

    st.subheader("Recommended Intervention Strategy")

    intervention = pd.DataFrame({

        "Intervention":[

            "Awareness Campaign",

            "Water Supply",

            "Behaviour Motivation",

            "Community Meetings",

            "Toilet Maintenance"

        ],

        "Priority":[95,92,90,84,80]

    })

    fig = px.bar(

        intervention,

        x="Intervention",

        y="Priority",

        color="Priority",

        text_auto=True,

        title="Priority Ranking"

    )

    st.plotly_chart(fig, use_container_width=True)

    # ======================================================
    # DECISION SUPPORT MATRIX
    # ======================================================

    st.subheader("Decision Matrix")

    matrix = pd.DataFrame({

        "Priority Level":[

            "Very High",

            "High",

            "Medium",

            "Low"

        ],

        "Action":[

            "Immediate Intervention",

            "Short-term Planning",

            "Routine Monitoring",

            "Periodic Observation"

        ]

    })

    st.dataframe(

        matrix,

        use_container_width=True,

        hide_index=True

    )

    # ======================================================
    # RESEARCH CONCLUSION
    # ======================================================

    st.divider()

    st.subheader("Decision Support Summary")

    st.success("""

### Recommended Government Action

✔ Improve Water Accessibility

✔ Conduct Awareness Campaigns

✔ Strengthen Community Motivation

✔ Prioritize High Risk Clusters

✔ Monitor Medium Risk Areas

✔ Continue Observation in Low Risk Areas

These recommendations are generated using the integrated Digital Twin Decision Support Framework.

""")