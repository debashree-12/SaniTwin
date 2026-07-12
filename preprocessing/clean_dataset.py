import os
import pandas as pd

UPLOAD_FOLDER = os.path.join(
    os.path.dirname(__file__),
    "..",
    "uploads"
)

UPLOAD_FOLDER = os.path.abspath(UPLOAD_FOLDER)


def latest_dataset():

    files = [
        f for f in os.listdir(UPLOAD_FOLDER)
        if f.endswith(".csv")
    ]

    latest = max(
        files,
        key=lambda x:
        os.path.getctime(
            os.path.join(
                UPLOAD_FOLDER,
                x
            )
        )
    )

    return os.path.join(
        UPLOAD_FOLDER,
        latest
    )


def clean_dataset():

    file = latest_dataset()

    df = pd.read_csv(file)

    original_rows = len(df)

    original_columns = len(df.columns)

    duplicate_rows = df.duplicated().sum()

    df.drop_duplicates(inplace=True)

    missing_before = df.isnull().sum().sum()

    numeric_columns = df.select_dtypes(
        include="number"
    ).columns

    df[numeric_columns] = df[
        numeric_columns
    ].fillna(
        df[numeric_columns].median()
    )

    object_columns = df.select_dtypes(
        include="object"
    ).columns

    df[object_columns] = df[
        object_columns
    ].fillna("Unknown")

    missing_after = df.isnull().sum().sum()

    cleaned_file = os.path.join(
        UPLOAD_FOLDER,
        "Cleaned_Dataset.csv"
    )

    df.to_csv(
        cleaned_file,
        index=False
    )

    return {

        "rows":original_rows,

        "columns":original_columns,

        "duplicates":duplicate_rows,

        "missing_before":missing_before,

        "missing_after":missing_after,

        "table":df.head(20).to_html(
            index=False,
            classes="table"
        )

    }