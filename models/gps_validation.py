# ==========================================================
# PHASE 3 : STEP 3.1
# LOAD DATASET & VALIDATE GPS COORDINATES
# File : models/gps_validation.py
# ==========================================================

import os
import pandas as pd


def validate_gps():

    print("="*70)
    print("PHASE 3 : STEP 3.1")
    print("LOAD DATASET & VALIDATE GPS")
    print("="*70)

    # ------------------------------------------------------
    # Input and Output Paths
    # ------------------------------------------------------

    input_file = "data/processed/sanitation_preprocessed.csv"

    output_file = "data/processed/sanitation_gps_validated.csv"

    # ------------------------------------------------------
    # Check File Exists
    # ------------------------------------------------------

    if not os.path.exists(input_file):

        return {

            "status": False,

            "message": "Input Dataset Not Found"

        }

    # ------------------------------------------------------
    # Load Dataset
    # ------------------------------------------------------

    df = pd.read_csv(input_file)

    print("\nDataset Loaded Successfully")

    print("Shape :", df.shape)

    # ------------------------------------------------------
    # Check Latitude Longitude Columns
    # ------------------------------------------------------

    required_columns = [

        "Latitude",

        "Longitude"

    ]

    for col in required_columns:

        if col not in df.columns:

            return {

                "status": False,

                "message": f"{col} Column Missing"

            }

    # ------------------------------------------------------
    # Remove Missing GPS
    # ------------------------------------------------------

    before = len(df)

    df = df.dropna(

        subset=[

            "Latitude",

            "Longitude"

        ]

    )

    after = len(df)

    removed_missing = before - after

    # ------------------------------------------------------
    # Remove Invalid Coordinates
    # ------------------------------------------------------

    df = df[

        (df["Latitude"] >= -90) &
        (df["Latitude"] <= 90) &
        (df["Longitude"] >= -180) &
        (df["Longitude"] <= 180)

    ]

    # ------------------------------------------------------
    # Save
    # ------------------------------------------------------

    df.to_csv(

        output_file,

        index=False

    )

    print("\nGPS Validation Completed")

    print("Missing GPS Removed :", removed_missing)

    print("Remaining Records :", len(df))

    print("\nSaved")

    print(output_file)

    return {

        "status": True,

        "rows": len(df),

        "removed": removed_missing,

        "file": output_file

    }