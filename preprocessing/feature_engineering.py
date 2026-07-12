# ==========================================================
# FEATURE ENGINEERING
# File : preprocessing/feature_engineering.py
# ==========================================================

import os
import pandas as pd

# ----------------------------------------------------------
# Upload Folder
# ----------------------------------------------------------

UPLOAD_FOLDER = os.path.join(
    os.getcwd(),
    "uploads"
)

# ----------------------------------------------------------
# Feature Engineering Function
# ----------------------------------------------------------

def feature_engineering():

    input_file = os.path.join(
        UPLOAD_FOLDER,
        "survey_clean.csv"
    )

    if not os.path.exists(input_file):

        raise FileNotFoundError(
            "survey_clean.csv not found inside uploads folder."
        )

    df = pd.read_csv(input_file)

    print("Dataset Loaded Successfully")
    print(df.head())

    # ------------------------------------------------------
    # Create Features
    # ------------------------------------------------------

    df["Toilet_Available"] = df["TA"]

    df["Toilet_Usage"] = df["TU"]

    df["Handwash_Habit"] = df["HH"]

    df["Water_Availability"] = df["WA"]

    df["Awareness"] = df["AW"]

    df["Latitude_New"] = df["Latitude"]

    df["Longitude_New"] = df["Longitude"]

    # ------------------------------------------------------
    # Risk Score
    # ------------------------------------------------------

    risk_score = []

    for i in range(len(df)):

        score = 0

        # Toilet Usage

        if str(df.loc[i, "TU"]).lower() in [
            "no",
            "never",
            "rarely"
        ]:

            score += 3

        # Hand Washing

        if str(df.loc[i, "HH"]).lower() in [
            "no",
            "sometimes"
        ]:

            score += 2

        # Awareness

        if str(df.loc[i, "AW"]).lower() in [
            "low",
            "no"
        ]:

            score += 2

        risk_score.append(score)

    df["Risk_Score"] = risk_score

    # ------------------------------------------------------
    # ODF Status
    # ------------------------------------------------------

    odf = []

    for x in df["Risk_Score"]:

        if x <= 2:

            odf.append("Safe")

        elif x <= 5:

            odf.append("Medium")

        else:

            odf.append("High")

    df["ODF_Status"] = odf

    # ------------------------------------------------------
    # Save New Dataset
    # ------------------------------------------------------

    output_file = os.path.join(
        UPLOAD_FOLDER,
        "feature_engineered_dataset.csv"
    )

    df.to_csv(
        output_file,
        index=False
    )

    print()

    print("="*60)

    print("Feature Engineering Completed")

    print("="*60)

    print()

    print("Saved File")

    print(output_file)

    return {

        "rows": len(df),

        "columns": len(df.columns),

        "safe": len(df[df["ODF_Status"] == "Safe"]),

        "medium": len(df[df["ODF_Status"] == "Medium"]),

        "high": len(df[df["ODF_Status"] == "High"]),

        "table": df.head(20).to_html(
            index=False,
            classes="table table-striped"
        )

    }


# ----------------------------------------------------------
# Test
# ----------------------------------------------------------

if __name__ == "__main__":

    feature_engineering()