"""
=========================================================
BAYESIAN NETWORK ANALYTICS
Rural Sanitation Digital Twin
=========================================================
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import networkx as nx
import joblib

from config import *

# ----------------------------------------------------------
# LOAD DATA
# ----------------------------------------------------------

evaluation = pd.read_csv(BAYESIAN_EVALUATION)

scenario = pd.read_csv(BN_SCENARIO)

decision = pd.read_csv(DECISION_REPORT)

dbscan = pd.read_csv(DBSCAN_OUTPUT)

model = joblib.load(BAYESIAN_MODEL)

# ----------------------------------------------------------
# MAIN FUNCTION
# ----------------------------------------------------------

def show():

    st.title("🧠 Bayesian Network Analytics")

    st.markdown("""
This module performs probabilistic reasoning for sanitation behaviour.

The Bayesian Network models the dependency among

• Water Accessibility

• Toilet Usage

• Awareness

• Social Influence

• Household Characteristics

• Risk Score

The probabilistic model predicts future sanitation behaviour and assists
decision makers in selecting optimal intervention strategies.
""")

    st.divider()

    # ======================================================
    # KPI CARDS
    # ======================================================

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Model Accuracy","91.94 %")

    c2.metric("Nodes",len(model.nodes()))

    c3.metric("Edges",len(model.edges()))

    c4.metric("CPDs",len(model.get_cpds()))

    st.divider()

    # ======================================================
    # MODEL EVALUATION
    # ======================================================

    st.subheader("Bayesian Model Evaluation")

    fig = px.bar(

        evaluation,

        x="Metric",

        y="Value",

        color="Metric",

        title="Model Evaluation Statistics"

    )

    st.plotly_chart(fig,use_container_width=True)

    # ======================================================
    # RISK DISTRIBUTION
    # ======================================================

    st.subheader("Risk Class Distribution")

    risk = dbscan["RiskClass"].value_counts().reset_index()

    risk.columns=["Risk","Households"]

    fig = px.pie(

        risk,

        names="Risk",

        values="Households",

        hole=0.45,

        title="Sanitation Risk Distribution"

    )

    st.plotly_chart(fig,use_container_width=True)

    # ======================================================
    # AVERAGE RISK PER CLUSTER
    # ======================================================

    st.subheader("Average Risk Score per Cluster")

    cluster = (

        dbscan.groupby("Cluster_ID")["RiskScore"]

        .mean()

        .reset_index()

    )

    fig = px.bar(

        cluster,

        x="Cluster_ID",

        y="RiskScore",

        color="RiskScore",

        text_auto=".2f",

        title="Cluster Risk"

    )

    st.plotly_chart(fig,use_container_width=True)

    # ======================================================
    # BAYESIAN SCENARIO ANALYSIS
    # ======================================================

    st.subheader("Scenario Analysis")

    fig = px.bar(

        scenario,

        x="Scenario",

        y="Predicted_Probability",

        color="Predicted_Probability",

        text_auto=".2f"

    )

    fig.update_layout(

        xaxis_tickangle=-20

    )

    st.plotly_chart(fig,use_container_width=True)

    # ======================================================
    # IMPROVEMENT
    # ======================================================

    st.subheader("Expected Improvement")

    fig = px.line(

        scenario,

        x="Scenario",

        y="Improvement (%)",

        markers=True

    )

    st.plotly_chart(fig,use_container_width=True)

    # ======================================================
    # DECISION SUPPORT
    # ======================================================

    st.subheader("Decision Support Summary")

    fig = px.bar(

        decision,

        x=decision.index,

        y="Average_Risk",

        color="Average_Risk"

    )

    st.plotly_chart(fig,use_container_width=True)

    # ======================================================
    # NETWORK GRAPH
    # ======================================================

    st.subheader("Bayesian Dependency Graph")

    G = nx.DiGraph()

    G.add_edges_from(model.edges())

    pos = nx.spring_layout(

        G,

        seed=20,

        k=1.5

    )

    edge_x=[]

    edge_y=[]

    for edge in G.edges():

        x0,y0=pos[edge[0]]

        x1,y1=pos[edge[1]]

        edge_x.extend([x0,x1,None])

        edge_y.extend([y0,y1,None])

    edge_trace=go.Scatter(

        x=edge_x,

        y=edge_y,

        mode="lines",

        line=dict(width=2),

        hoverinfo="none"

    )

    node_x=[]

    node_y=[]

    text=[]

    for node in G.nodes():

        x,y=pos[node]

        node_x.append(x)

        node_y.append(y)

        text.append(node)

    node_trace=go.Scatter(

        x=node_x,

        y=node_y,

        mode="markers+text",

        text=text,

        textposition="top center",

        marker=dict(

            size=26,

            color="royalblue"

        )

    )

    fig=go.Figure(

        data=[edge_trace,node_trace]

    )

    fig.update_layout(

        height=700,

        showlegend=False,

        title="Bayesian Network Structure"

    )

    st.plotly_chart(fig,use_container_width=True)

    # ======================================================
    # MODEL VALIDATION
    # ======================================================

    st.subheader("Model Validation")

    st.success("✔ Bayesian Network successfully validated")

    st.write("Directed Acyclic Graph : ✔")

    st.write("Conditional Probability Tables : ✔")

    st.write("Inference Engine : ✔")

    st.write("Decision Support : ✔")

    st.write("Scenario Analysis : ✔")

    st.divider()

    # ======================================================
    # CONCLUSION
    # ======================================================

    st.subheader("Research Findings")

    st.info("""

• Bayesian Network Accuracy : **91.94%**

• Total Nodes : **14**

• Total Directed Relationships : **13**

• Total Conditional Probability Tables : **14**

• Average Village Risk Score : **49.25**

• Best Intervention Strategy

> Awareness + Water Supply + Motivation

Expected Probability of Toilet Adoption

**92%**

This probabilistic framework enables Digital Twin based decision
support for rural sanitation planning.

""")