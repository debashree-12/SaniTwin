# ==========================================================
# PHASE 3 : STEP 3.3
# OPTIMIZE DBSCAN PARAMETERS
# File : models/optimize_dbscan.py
# ==========================================================

import pandas as pd
import numpy as np

from sklearn.cluster import DBSCAN
from sklearn.metrics import silhouette_score


def optimize_dbscan(eps):

    df = pd.read_csv(

        "data/processed/sanitation_gps_validated.csv"

    )

    coords = np.radians(

        df[

            [

                "Latitude",

                "Longitude"

            ]

        ].values

    )

    earth_radius = 6371000

    eps = eps / earth_radius

    results = []

    for min_pts in range(3,11):

        model = DBSCAN(

            eps=eps,

            min_samples=min_pts,

            metric="haversine",

            algorithm="ball_tree"

        )

        labels = model.fit_predict(coords)

        clusters = len(set(labels))

        if -1 in labels:

            clusters -= 1

        noise = np.sum(labels==-1)

        noise_ratio = round(

            noise/len(df)*100,

            2

        )

        sil = np.nan

        if clusters > 1:

            mask = labels != -1

            if len(set(labels[mask])) > 1:

                sil = silhouette_score(

                    coords[mask],

                    labels[mask]

                )

        results.append(

            [

                min_pts,

                clusters,

                noise,

                noise_ratio,

                sil

            ]

        )

    report = pd.DataFrame(

        results,

        columns=[

            "Min_Samples",

            "Clusters",

            "Noise",

            "Noise_Ratio",

            "Silhouette"

        ]

    )

    report.to_csv(

        "uploads/dbscan_parameter_report.csv",

        index=False

    )

    best = report.dropna().sort_values(

        by=[

            "Silhouette",

            "Noise_Ratio"

        ],

        ascending=[

            False,

            True

        ]

    ).iloc[0]

    return {

        "table": report,

        "best_eps": eps,

        "best_min_samples": int(best["Min_Samples"])

    }