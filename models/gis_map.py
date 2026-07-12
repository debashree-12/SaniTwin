# ==========================================================
# PHASE 3 : STEP 3.6
# GIS HOTSPOT MAP
# File : models/gis_map.py
# ==========================================================

import os
import pandas as pd
import folium


def generate_hotspot_map():

    print("="*70)
    print("STEP 3.6")
    print("GIS HOTSPOT MAP")
    print("="*70)

    input_file = "uploads/dbscan_output.csv"

    output_map = "results/dbscan_hotspot_map.html"

    df = pd.read_csv(input_file)

    center_lat = df["Latitude"].mean()
    center_lon = df["Longitude"].mean()

    m = folium.Map(
        location=[center_lat, center_lon],
        zoom_start=16,
        tiles="OpenStreetMap"
    )

    colors = [
        "red",
        "blue",
        "green",
        "orange",
        "purple",
        "darkred",
        "cadetblue",
        "darkgreen",
        "pink",
        "beige",
        "darkblue",
        "lightgreen",
        "gray",
        "black"
    ]

    for _, row in df.iterrows():

        cluster = row["Cluster_ID"]

        if cluster == -1:
            color = "black"
            label = "Noise"

        else:
            color = colors[int(cluster) % len(colors)]
            label = f"Cluster {int(cluster)}"

        folium.CircleMarker(

            location=[
                row["Latitude"],
                row["Longitude"]
            ],

            radius=6,

            color=color,

            fill=True,

            fill_color=color,

            fill_opacity=0.85,

            popup=f"""

Twin ID : {row['Twin_ID']}

Cluster : {label}

Risk Score : {row['RiskScore']}

Risk Class : {row['RiskClass']}
