"""
=========================================================
GIS DIGITAL TWIN DASHBOARD
Spatial Hotspot Visualization
=========================================================
"""

import streamlit as st
import pandas as pd
import os

from streamlit.components.v1 import html

from config import *

# ---------------------------------------------------------
# LOAD DATA
# ---------------------------------------------------------

dbscan = pd.read_csv(DBSCAN_OUTPUT)

# ---------------------------------------------------------
# MAIN FUNCTION
# ---------------------------------------------------------

def show():

    st.title("🗺 GIS Digital Twin Dashboard")

    st.markdown("""
The GIS module visualizes the spatial distribution of sanitation
behaviour using DBSCAN clustering.

The Digital Twin continuously represents every household in the
village together with its cluster membership and risk level.

The hotspot map enables researchers and government agencies to
identify sanitation intervention zones.
""")

    st.divider()

    # ---------------------------------------------------------
    # KPI CARDS
    # ---------------------------------------------------------

    total_households = len(dbscan)

    total_clusters = dbscan["Cluster_ID"].nunique() - (
        1 if -1 in dbscan["Cluster_ID"].values else 0
    )

    noise_points = (dbscan["Cluster_ID"] == -1).sum()

    avg_risk = round(dbscan["RiskScore"].mean(), 2)

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Households", total_households)

    c2.metric("Clusters", total_clusters)

    c3.metric("Noise Points", noise_points)

    c4.metric("Average Risk", avg_risk)

    st.divider()

    # ---------------------------------------------------------
    # GIS MAP
    # ---------------------------------------------------------

    st.subheader("Interactive Digital Twin Map")

    if os.path.exists(DBSCAN_MAP):

        with open(DBSCAN_MAP, "r", encoding="utf-8") as f:

            source = f.read()

        html(source, height=700)

    else:

        st.warning("DBSCAN Hotspot Map not found.")

    st.divider()

    # ---------------------------------------------------------
    # SPATIAL STATISTICS
    # ---------------------------------------------------------

    st.subheader("Spatial Cluster Summary")

    summary = (

        dbscan

        .groupby("Cluster_ID")

        .agg(

            Households=("Cluster_ID", "count"),

            Average_Risk=("RiskScore", "mean"),

            Mean_Latitude=("Latitude", "mean"),

            Mean_Longitude=("Longitude", "mean")

        )

        .reset_index()

    )

    summary["Average_Risk"] = summary["Average_Risk"].round(2)

    st.dataframe(

        summary,

        use_container_width=True,

        hide_index=True

    )

    st.divider()

    # ---------------------------------------------------------
    # HOTSPOT LEVEL
    # ---------------------------------------------------------

    st.subheader("Hotspot Classification")

    def hotspot(score):

        if score >= 60:
            return "🔴 High"

        elif score >= 40:
            return "🟠 Medium"

        else:
            return "🟢 Low"

    summary["Hotspot"] = summary["Average_Risk"].apply(hotspot)

    st.dataframe(

        summary[

            [

                "Cluster_ID",

                "Households",

                "Average_Risk",

                "Hotspot"

            ]

        ],

        use_container_width=True,

        hide_index=True

    )

    st.divider()

    # ---------------------------------------------------------
    # RESEARCH OBSERVATIONS
    # ---------------------------------------------------------

    st.subheader("Research Interpretation")

    st.info("""

### Spatial Analysis

• DBSCAN identifies geographically connected sanitation behaviour zones.

• Each cluster represents households having similar spatial behaviour.

• Noise households are isolated observations that do not belong to any
major cluster.

• High-risk clusters require immediate sanitation intervention.

• Medium-risk clusters require behavioural awareness campaigns.

• Low-risk clusters indicate comparatively better sanitation practices.

The GIS Digital Twin continuously updates these hotspot locations
whenever new survey data becomes available.

""")

    st.divider()

    # ---------------------------------------------------------
    # POLICY RECOMMENDATIONS
    # ---------------------------------------------------------

    st.success("""

## Policy Recommendation

✔ Prioritize High Risk Clusters

✔ Improve Water Supply

✔ Strengthen Behavioural Awareness

✔ Conduct Community Meetings

✔ Monitor Cluster Evolution using the Digital Twin

✔ Re-run DBSCAN periodically with updated survey data

""")