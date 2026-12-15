
from failure_prediction import predict_failure
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATASET_DIR = BASE_DIR / "dataset"


def get_maintenance_priority():

    risks = predict_failure()

    machines = pd.read_csv(
        DATASET_DIR / "machine_data.csv"
    )

    results = []

    for risk in risks:

        machine = machines[
            machines["machine_id"] == risk["machine_id"]
        ].iloc[0]

        # Assign criticality score
        criticality_score = {
            "High": 30,
            "Medium": 20,
            "Low": 10
        }.get(machine["criticality"], 10)

        # Calculate priority score
        priority_score = (
            risk["failure_risk"] * 0.7
            + criticality_score
        )

        # Classify maintenance priority
        if priority_score >= 70:
            priority_level = "High"

        elif priority_score >= 40:
            priority_level = "Medium"

        else:
            priority_level = "Low"

        results.append({

            "machine_id": risk["machine_id"],

            "machine_name": risk["machine_name"],

            "failure_risk": risk["failure_risk"],

            "criticality": machine["criticality"],

            "priority_score": round(priority_score, 2),

            "priority_level": priority_level

        })

    # Sort machines by priority score
    results.sort(
        key=lambda x: x["priority_score"],
        reverse=True
    )

    # Assign priority rank
    for index, item in enumerate(results, start=1):

        item["priority_rank"] = index

    return results


if __name__ == "__main__":

    print(get_maintenance_priority())
