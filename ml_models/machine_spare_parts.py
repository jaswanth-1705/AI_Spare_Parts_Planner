
from pathlib import Path
import sys

BASE_DIR = Path(__file__).resolve().parent.parent

sys.path.insert(0, str(BASE_DIR / "backend"))

from database import get_maintenance_history, get_spare_parts
from failure_prediction import predict_failure
from reorder_recommendation import get_reorder_recommendations


def get_machine_spare_parts():

    # Load datasets
    history = get_maintenance_history()
    parts = get_spare_parts()

    # Get machine failure risk
    failure_data = predict_failure()

    # Get reorder recommendations
    reorder_data = get_reorder_recommendations()

    # Create lookup dictionaries
    failure_lookup = {
        item["machine_id"]: item
        for item in failure_data
    }

    reorder_lookup = {
        item["part_name"]: item
        for item in reorder_data
    }

    recommendations = []

    # Process maintenance records
    for _, record in history.iterrows():

        machine_id = record["machine_id"]
        part_name = record["parts_replaced"]

        # Find machine information
        machine = failure_lookup.get(machine_id)

        # Find spare part information
        part_rows = parts[
            parts["part_name"] == part_name
        ]

        if machine is None or part_rows.empty:
            continue

        part = part_rows.iloc[0]

        reorder = reorder_lookup.get(part_name, {})

        recommendations.append({

            "machine_id": machine_id,

            "machine_name": machine["machine_name"],

            "failure_risk": float(machine["failure_risk"]),
            "risk_level": machine["risk_level"],

            "part_name": part_name,

            "available_stock": int(
                part["available_stock"]
            ),

            "monthly_usage": int(
                part["monthly_usage"]
            ),

            "reorder_point": reorder.get(
                "reorder_point", 0
            ),

            "suggested_order_quantity": reorder.get(
                "suggested_order_quantity", 0
            ),

            "stock_status": reorder.get(
                "status", "Unknown"
            )

        })

    return recommendations


if __name__ == "__main__":

    result = get_machine_spare_parts()

    for item in result:
        print(item)
