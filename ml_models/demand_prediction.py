
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATASET_DIR = BASE_DIR / "dataset"

def predict_demand():
    data = pd.read_csv(DATASET_DIR / "production_data.csv")

    # Convert part IDs into numerical values
    data["part_code"] = pd.factorize(data["part_id"])[0]

    features = [
        "month",
        "part_code",
        "units_produced",
        "operating_hours"
    ]

    X = data[features]
    y = data["parts_used"]

    model = RandomForestRegressor(
        n_estimators=100,
        random_state=42
    )

    model.fit(X, y)

    results = []

    for part_id in data["part_id"].unique():
        part_data = data[data["part_id"] == part_id]

        latest = part_data.iloc[-1]

        next_month = latest["month"] + 1

        prediction_input = pd.DataFrame([{
            "month": next_month,
            "part_code": latest["part_code"],
            "units_produced": latest["units_produced"],
            "operating_hours": latest["operating_hours"]
        }])

        predicted = model.predict(prediction_input)[0]

        results.append({
            "part_id": part_id,
            "predicted_demand": max(0, round(predicted))
        })

    return results


if __name__ == "__main__":
    print(predict_demand())
