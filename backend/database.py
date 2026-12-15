
import pandas as pd
from pathlib import Path

# Find the main project directory
BASE_DIR = Path(__file__).resolve().parent.parent
DATASET_DIR = BASE_DIR / "dataset"


def load_dataset(filename):
    file_path = DATASET_DIR / filename

    if not file_path.exists():
        raise FileNotFoundError(
            f"Dataset not found: {file_path}"
        )

    return pd.read_csv(file_path)


def get_spare_parts():
    return load_dataset("spare_parts.csv")


def get_machines():
    return load_dataset("machine_data.csv")


def get_maintenance_history():
    return load_dataset("maintenance_history.csv")


def get_production_data():
    return load_dataset("production_data.csv")
