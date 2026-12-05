from pathlib import Path
import pandas as pd


def load_csv(file_path):
    """
    Load a CSV dataset and return it as a DataFrame.
    """

    file_path = Path(file_path)

    # Check whether the file exists
    if not file_path.exists():
        raise FileNotFoundError(
            f"File not found: {file_path}"
        )

    # Read the CSV file
    try:
        data = pd.read_csv(file_path)

    except pd.errors.EmptyDataError:
        raise ValueError("The CSV file is empty.")

    # Check whether the dataset has records
    if data.empty:
        raise ValueError("The dataset contains no records.")

    return data