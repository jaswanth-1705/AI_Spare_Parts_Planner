
import pandas as pd
from pathlib import Path
from sklearn.ensemble import RandomForestClassifier

BASE_DIR = Path(__file__).resolve().parent.parent
DATASET_DIR = BASE_DIR / "dataset"

def predict_failure():
    data = pd.read_csv(DATASET_DIR / "machine_data.csv")

    # Demonstration labels derived from sample conditions.
    # Replace these with verified historical failure outcomes
    # when real training data becomes available.
    data["failure_label"] = (
        (data["temperature"] >= 85) |
        (data["vibration"] >= 8) |
        (data["failures_last_year"] >= 4)
    ).astype(int)

    features = [
        "operating_hours",
        "temperature",
        "vibration",
        "failures_last_year"
    ]

    X = data[features]
    y = data["failure_label"]

    model = RandomForestClassifier(
        n_estimators=100,
        random_state=42
    )

    model.fit(X, y)

    probabilities = model.predict_proba(X)[:, 1]

    results = []

    for index, row in data.iterrows():
        risk = round(probabilities[index] * 100, 2)

        if risk >= 70:
            status = "High"
        elif risk >= 40:
            status = "Medium"
        else:
            status = "Low"

        results.append({
            "machine_id": row["machine_id"],
            "machine_name": row["machine_name"],
            "failure_risk": risk,
            "risk_level": status
        })

    return results


if __name__ == "__main__":
    print(predict_failure())
