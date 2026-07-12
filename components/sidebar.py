"""
==========================================================
SIDEBAR COMPONENT
Rural Sanitation Digital Twin
Bayesian Decision Support Dashboard
==========================================================
"""

import streamlit as st


def sidebar():

    st.sidebar.image(
        "assets/logo.png",
        width=120
    )

    st.sidebar.markdown(
        """
        # Rural Sanitation
        ### Digital Twin DSS
        Bayesian Network
        """
    )

    st.sidebar.markdown("---")

    page = st.sidebar.radio(

        "Navigation",

        [

            "Overview",

            "DBSCAN Hotspots",

            "Bayesian Network",

            "Decision Support",

            "Scenario Analysis",

            "GIS Dashboard"

        ]

    )

    st.sidebar.markdown("---")

    st.sidebar.info(

        """
        **Internship Project**

        PMEC Berhampur

        Digital Twin for Rural Sanitation

        Bayesian Decision Support System
        """

    )

    return page