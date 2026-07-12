# ==========================================================
# PHASE 3 : STEP 3.2
# K-DISTANCE GRAPH
# File : models/kdistance.py
# ==========================================================

import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from sklearn.neighbors import NearestNeighbors


def generate_kdistance():

    print("="*70)
    print("STEP 3.2")
    print("K-DISTANCE GRAPH")
    print("="*70)

    input_file = "data/processed/sanitation_gps_validated.csv"

    output_graph = "static/images/k_distances.png"

    df = pd.read_csv(input_file)

    X = df[

        [

            "Latitude",

            "Longitude"

        ]

    ].values

    min_samples = 5

    nbrs = NearestNeighbors(

        n_neighbors=min_samples

    )

    nbrs.fit(X)

    distances, indices = nbrs.kneighbors(X)

    k_distance = np.sort(

        distances[:, min_samples-1]

    )

    plt.figure(figsize=(10,6))

    plt.plot(

        k_distance,

        color="blue",

        linewidth=2

    )

    plt.xlabel("Sorted Households")

    plt.ylabel("Distance")

    plt.title("K-Distance Graph")

    plt.grid(True)

    plt.tight_layout()

    os.makedirs(

        "static/images",

        exist_ok=True

    )

    plt.savefig(output_graph)

    plt.close()

    suggested_eps = round(

        np.percentile(

            k_distance,

            95

        ),

        5

    )

    print("Suggested Epsilon :", suggested_eps)

    return {

        "graph": output_graph,

        "eps": suggested_eps

    }