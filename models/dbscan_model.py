# ==========================================================
# PHASE 3 : STEP 3.2 – STEP 3.8
# File : models/dbscan_model.py
# ==========================================================

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import folium

from sklearn.cluster import DBSCAN
from sklearn.neighbors import NearestNeighbors
from sklearn.metrics import silhouette_score


def run_dbscan():

    # ======================================================
    # FILE PATHS
    # ======================================================

    INPUT = "data/processed/dashboard_dataset.csv"

    OUTPUT = "uploads/dbscan_output.csv"

    MAP_FILE = "static/maps/dbscan_hotspot_map.html"

    GRAPH_FILE = "static/graphs/k_distance.png"

    os.makedirs("uploads", exist_ok=True)
    os.makedirs("static/maps", exist_ok=True)
    os.makedirs("static/graphs", exist_ok=True)

    # ======================================================
    # LOAD DATASET
    # ======================================================

    if not os.path.exists(INPUT):
        raise FileNotFoundError(f"{INPUT} not found")

    if os.path.getsize(INPUT) == 0:
        raise ValueError(f"{INPUT} is empty")

    df = pd.read_csv(INPUT)

    print("Dataset Loaded Successfully")
    print(df.shape)

    # ======================================================
    # CHECK REQUIRED COLUMNS
    # ======================================================

    required = [
        "Latitude",
        "Longitude",
        "TU",
        "HH",
        "WA",
        "TA",
        "SI",
        "AW"
    ]

    for col in required:

        if col not in df.columns:

            raise ValueError(f"Missing Column : {col}")

    # ======================================================
    # CREATE RISK SCORE
    # ======================================================

    if "RiskScore" not in df.columns:

        df["RiskScore"] = (
            df["TU"] +
            df["HH"] +
            df["WA"] +
            df["SI"] +
            df["AW"]
        )

    # ======================================================
    # CREATE RISK CLASS
    # ======================================================

    if "RiskClass" not in df.columns:

        def classify(score):

            if score >= 10:
                return "High"

            elif score >= 5:
                return "Medium"

            else:
                return "Low"

        df["RiskClass"] = df["RiskScore"].apply(classify)

    # ======================================================
    # STEP 3.2
    # K DISTANCE GRAPH
    # ======================================================

    gps = df[["Latitude", "Longitude"]].values

    nbrs = NearestNeighbors(n_neighbors=5)

    nbrs.fit(gps)

    distances, _ = nbrs.kneighbors(gps)

    distance = np.sort(distances[:, 4])

    plt.figure(figsize=(8,5))

    plt.plot(distance,color="blue")

    plt.title("K-Distance Plot")

    plt.xlabel("Sorted Households")

    plt.ylabel("Distance")

    plt.grid(True)

    plt.tight_layout()

    plt.savefig(GRAPH_FILE)

    plt.close()

    # ======================================================
    # STEP 3.4
    # DBSCAN
    # ======================================================

    coords = np.radians(df[["Latitude","Longitude"]].values)

    eps_meter = 60

    earth_radius = 6371000

    eps = eps_meter / earth_radius

    db = DBSCAN(

        eps=eps,

        min_samples=5,

        metric="haversine",

        algorithm="ball_tree"

    )

    labels = db.fit_predict(coords)

    df["Cluster_ID"] = labels

    # ======================================================
    # Twin ID
    # ======================================================

    df["Twin_ID"] = [

        f"DT_{i:04d}"

        for i in range(1,len(df)+1)

    ]

    # ======================================================
    # SUMMARY
    # ======================================================

    total = len(df)

    clusters = len(set(labels))

    if -1 in labels:

        clusters -= 1

    noise = np.sum(labels==-1)

    noise_percent = round((noise/total)*100,2)

    # ======================================================
    # STEP 3.5
    # SILHOUETTE
    # ======================================================

    mask = labels != -1

    silhouette = 0

    if len(set(labels[mask])) > 1:

        silhouette = round(

            silhouette_score(

                coords[mask],

                labels[mask]

            ),

            4

        )

    # ======================================================
    # CLUSTER SUMMARY
    # ======================================================

    cluster_summary = (

        df.groupby("Cluster_ID")

        .agg(

            Households=("Cluster_ID","count"),

            Average_Risk=("RiskScore","mean"),

            Average_Water=("WA","mean"),

            Average_TU=("TU","mean"),

            Average_HH=("HH","mean")

        )

        .reset_index()

    )

    cluster_summary = cluster_summary.round(2)

    # ======================================================
    # STEP 3.6
    # GIS MAP
    # ======================================================

    center = [

        df["Latitude"].mean(),

        df["Longitude"].mean()

    ]

    m = folium.Map(

        location=center,

        zoom_start=16

    )

    colors = [

        "red",

        "blue",

        "green",

        "orange",

        "purple",

        "cadetblue",

        "darkgreen",

        "pink",

        "gray",

        "brown",

        "black"

    ]

    for _, row in df.iterrows():

        cid = row["Cluster_ID"]

        if cid == -1:

            color = "black"

        else:

            color = colors[int(cid)%len(colors)]

        folium.CircleMarker(

            location=[

                row["Latitude"],

                row["Longitude"]

            ],

            radius=5,

            color=color,

            fill=True,

            fill_color=color,

            fill_opacity=0.9,

            popup=f"""

            Household : {row.get('HH_ID','N/A')}<br>

            Cluster : {cid}<br>

            Risk Score : {row['RiskScore']}<br>

            Risk Class : {row['RiskClass']}

            """

        ).add_to(m)

    m.save(MAP_FILE)

    # ======================================================
    # SAVE OUTPUT
    # ======================================================

    df.to_csv(OUTPUT,index=False)

    # ======================================================
    # HTML TABLES
    # ======================================================

    preview = df.head(25).to_html(

        index=False,

        classes="table table-striped"

    )

    cluster_table = cluster_summary.to_html(

        index=False,

        classes="table table-bordered"

    )

    # ======================================================
    # RETURN
    # ======================================================

    return {

        "total": total,

        "clusters": clusters,

        "noise": noise,

        "noise_percent": noise_percent,

        "silhouette": silhouette,

        "table": preview,

        "cluster_table": cluster_table,

        "graph": "graphs/k_distance.png",

        "map": "maps/dbscan_hotspot_map.html"

    }