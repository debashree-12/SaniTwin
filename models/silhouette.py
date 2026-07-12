# ==========================================================
# PHASE 3 : STEP 3.5
# DBSCAN EVALUATION
# File : models/silhouette.py
# ==========================================================

import numpy as np
import pandas as pd

from sklearn.metrics import silhouette_score


def evaluate_clusters():

    print("="*70)

    print("STEP 3.5")

    print("DBSCAN EVALUATION")

    print("="*70)

    df = pd.read_csv(

        "uploads/dbscan_output.csv"

    )

    coords = np.radians(

        df[

            [

                "Latitude",

                "Longitude"

            ]

        ].values

    )

    labels = df["Cluster_ID"].values

    total = len(df)

    clusters = len(set(labels))

    if -1 in labels:

        clusters -= 1

    noise = np.sum(labels==-1)

    noise_ratio = round(

        noise/total*100,

        2

    )

    mask = labels!=-1

    silhouette = None

    if len(set(labels[mask]))>1:

        silhouette = round(

            silhouette_score(

                coords[mask],

                labels[mask]

            ),

            4

        )

    if silhouette is None:

        cluster_quality = "Not Applicable"

    elif silhouette > 0.50:

        cluster_quality = "Excellent"

    elif silhouette > 0.25:

        cluster_quality = "Good"

    else:

        cluster_quality = "Weak"

    if noise_ratio <10:

        noise_quality="Very Low"

    elif noise_ratio<25:

        noise_quality="Moderate"

    else:

        noise_quality="High"

    print()

    print("Clusters :",clusters)

    print("Noise :",noise)

    print("Noise % :",noise_ratio)

    print("Silhouette :",silhouette)

    print("Cluster Quality :",cluster_quality)

    print("Noise Quality :",noise_quality)

    return{

        "clusters":clusters,

        "noise":noise,

        "noise_ratio":noise_ratio,

        "silhouette":silhouette,

        "cluster_quality":cluster_quality,

        "noise_quality":noise_quality

    }