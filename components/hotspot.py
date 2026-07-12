"""
==========================================================
HOTSPOT ANALYTICS
Rural Sanitation Digital Twin
DBSCAN Cluster Visualization
==========================================================
"""

import streamlit as st
import pandas as pd
import plotly.express as px

from config import *

# ---------------------------------------------------------
# LOAD DATA
# ---------------------------------------------------------

df = pd.read_csv(DBSCAN_OUTPUT)


# ---------------------------------------------------------
# HOTSPOT PAGE
# ---------------------------------------------------------

def show():

    st.title("🔥 DBSCAN Hotspot Analytics")

    st.markdown("""
This module visualizes the spatial clusters identified using the
DBSCAN algorithm.

The objective is to identify sanitation hotspot regions based on
household behaviour, sanitation practices and spatial proximity.

The identified clusters assist planners in prioritizing sanitation
interventions.
""")

    st.divider()

    # ---------------------------------------------------------
    # KPI SECTION
    # ---------------------------------------------------------

    total_clusters = df["Cluster_ID"].nunique() - 1

    total_noise = len(df[df["Cluster_ID"] == -1])

    hotspot_households = len(df[df["RiskClass"] == "High"])

    average_risk = round(df["RiskScore"].mean(), 2)

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Clusters", total_clusters)
    c2.metric("Noise Points", total_noise)
    c3.metric("High Risk HH", hotspot_households)
    c4.metric("Average Risk", average_risk)

    st.divider()

    # ---------------------------------------------------------
    # CLUSTER SIZE
    # ---------------------------------------------------------

    st.subheader("Cluster Size Distribution")

    cluster_size = (
        df.groupby("Cluster_ID")
        .size()
        .reset_index(name="Households")
        .sort_values("Households", ascending=False)
    )

    fig = px.bar(

        cluster_size,

        x="Cluster_ID",

        y="Households",

        color="Households",

        text="Households",

        title="Number of Households in each DBSCAN Cluster"

    )

    fig.update_layout(height=500)

    st.plotly_chart(fig, use_container_width=True)

    # ---------------------------------------------------------
    # AVERAGE RISK PER CLUSTER
    # ---------------------------------------------------------

    st.subheader("Average Risk Score per Cluster")

    cluster_risk = (

        df.groupby("Cluster_ID")["RiskScore"]

        .mean()

        .reset_index()

    )

    fig2 = px.bar(

        cluster_risk,

        x="Cluster_ID",

        y="RiskScore",

        color="RiskScore",

        text_auto=".2f",

        title="Average Sanitation Risk Score"

    )

    fig2.update_layout(height=500)

    st.plotly_chart(fig2, use_container_width=True)

    # ---------------------------------------------------------
    # RISK CLASS INSIDE CLUSTERS
    # ---------------------------------------------------------

    st.subheader("Risk Class Distribution Across Clusters")

    cluster_riskclass = (

        df.groupby(

            ["Cluster_ID", "RiskClass"]

        )

        .size()

        .reset_index(name="Households")

    )

    fig3 = px.bar(

        cluster_riskclass,

        x="Cluster_ID",

        y="Households",

        color="RiskClass",

        barmode="stack",

        title="High / Medium / Low Risk Households"

    )

    fig3.update_layout(height=550)

    st.plotly_chart(fig3, use_container_width=True)

    # ---------------------------------------------------------
    # TOP RISK CLUSTERS
    # ---------------------------------------------------------

    st.subheader("Top High Risk Clusters")

    top = (

        cluster_risk

        .sort_values(

            "RiskScore",

            ascending=False

        )

        .head(5)

    )

    fig4 = px.bar(

        top,

        x="Cluster_ID",

        y="RiskScore",

        color="RiskScore",

        text_auto=".2f",

        title="Top Five High Risk Clusters"

    )

    st.plotly_chart(fig4, use_container_width=True)

    # ---------------------------------------------------------
    # SCATTER PLOT
    # ---------------------------------------------------------

    st.subheader("Risk Score vs Cluster")

    fig5 = px.scatter(

        df,

        x="Cluster_ID",

        y="RiskScore",

        color="RiskClass",

        hover_data=["Twin_ID"],

        title="Risk Distribution inside Clusters"

    )

    st.plotly_chart(fig5, use_container_width=True)

    # ---------------------------------------------------------
    # SUMMARY
    # ---------------------------------------------------------

    st.divider()

    st.subheader("Cluster Interpretation")

    st.info("""

**Interpretation**

• Cluster 0–10 represent dense household regions identified using DBSCAN.

• Noise points (-1) represent isolated households.

• Higher average risk clusters indicate priority intervention zones.

• High-risk clusters require awareness campaigns, water accessibility improvement and behavioural interventions.

• Low-risk clusters represent relatively sustainable sanitation behaviour.

""")