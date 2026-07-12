"""
=========================================================
Bayesian Scenario Analysis
Digital Twin Decision Support
Flask Helper Module
=========================================================
"""

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from config import BN_SCENARIO


# =========================================================
# LOAD SCENARIO DATA
# =========================================================

def load_scenario():

    """
    Load Scenario Analysis CSV
    """

    df = pd.read_csv(BN_SCENARIO)

    return df


# =========================================================
# KPI CALCULATION
# =========================================================

def get_kpi(df):

    baseline = df.iloc[0]["Predicted_Probability"]

    best = df.loc[
        df["Predicted_Probability"].idxmax()
    ]

    return {

        "baseline": round(baseline * 100, 2),

        "best_scenario": best["Scenario"],

        "best_probability": round(
            best["Predicted_Probability"] * 100,
            2
        ),

        "improvement": round(
            best["Improvement (%)"],
            2
        )

    }


# =========================================================
# BAR CHART
# =========================================================

def scenario_bar_chart(df):

    fig = px.bar(

        df,

        x="Scenario",

        y="Predicted_Probability",

        color="Predicted_Probability",

        text_auto=".2f",

        title="Bayesian Scenario Comparison"

    )

    fig.update_layout(

        template="plotly_white",

        height=450,

        xaxis_title="Scenario",

        yaxis_title="Probability",

        xaxis_tickangle=-20

    )

    return fig.to_html(full_html=False)


# =========================================================
# LINE CHART
# =========================================================

def improvement_chart(df):

    fig = px.line(

        df,

        x="Scenario",

        y="Improvement (%)",

        markers=True,

        title="Expected Improvement"

    )

    fig.update_traces(

        line_width=4,

        marker_size=10

    )

    fig.update_layout(

        template="plotly_white",

        height=450

    )

    return fig.to_html(full_html=False)


# =========================================================
# RADAR CHART
# =========================================================

def radar_chart(df):

    fig = go.Figure()

    fig.add_trace(

        go.Scatterpolar(

            r=df["Predicted_Probability"] * 100,

            theta=df["Scenario"],

            fill="toself",

            name="Probability"

        )

    )

    fig.update_layout(

        polar=dict(

            radialaxis=dict(

                visible=True,

                range=[0, 100]

            )

        ),

        template="plotly_white",

        height=500

    )

    return fig.to_html(full_html=False)


# =========================================================
# BASELINE VS BEST
# =========================================================

def comparison_chart(df):

    baseline = df.iloc[0]["Predicted_Probability"]

    best = df.loc[
        df["Predicted_Probability"].idxmax()
    ]

    comparison = pd.DataFrame({

        "Category": [

            "Current",

            "Best"

        ],

        "Probability": [

            baseline * 100,

            best["Predicted_Probability"] * 100

        ]

    })

    fig = px.bar(

        comparison,

        x="Category",

        y="Probability",

        color="Probability",

        text_auto=".1f"

    )

    fig.update_layout(

        template="plotly_white",

        height=400

    )

    return fig.to_html(full_html=False)


# =========================================================
# ROADMAP TABLE
# =========================================================

def implementation_roadmap():

    roadmap = pd.DataFrame({

        "Priority": [

            1,

            2,

            3,

            4,

            5

        ],

        "Action": [

            "Improve Water Supply",

            "Conduct Awareness Campaign",

            "Increase Behaviour Motivation",

            "Strengthen Community Participation",

            "Continuous Digital Twin Monitoring"

        ]

    })

    return roadmap


# =========================================================
# POLICY RECOMMENDATION
# =========================================================

def recommendation(df):

    best = df.loc[
        df["Predicted_Probability"].idxmax()
    ]

    return {

        "scenario": best["Scenario"],

        "probability": round(
            best["Predicted_Probability"] * 100,
            2
        ),

        "improvement": round(
            best["Improvement (%)"],
            2
        )

    }