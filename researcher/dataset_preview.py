import pandas as pd
import os

UPLOAD_FOLDER = os.path.join(
    os.path.dirname(__file__),
    "..",
    "uploads"
)

UPLOAD_FOLDER = os.path.abspath(UPLOAD_FOLDER)


def get_latest_dataset():

    files = os.listdir(UPLOAD_FOLDER)

    csv_files = [f for f in files if f.endswith(".csv")]

    if len(csv_files) == 0:
        return None

    latest = max(
        csv_files,
        key=lambda x: os.path.getctime(
            os.path.join(UPLOAD_FOLDER, x)
        )
    )

    return os.path.join(
        UPLOAD_FOLDER,
        latest
    )


def preview_dataset():

    dataset = get_latest_dataset()

    if dataset is None:
        return None

    df = pd.read_csv(dataset)

    return {

        "rows": df.shape[0],

        "columns": df.shape[1],

        "column_names": list(df.columns),

        "missing": df.isnull().sum().sum(),

        "table": df.head(15).to_html(
            classes="table table-striped",
            index=False
        )

    }