
from pathlib import Path
import sys

BASE_DIR = Path(__file__).resolve().parent.parent

sys.path.insert(0, str(BASE_DIR / "backend"))

from database import get_maintenance_history

from failure_prediction import predict_failure
from maintenance_priority import get_maintenance_priority


def get_maintenance_explanations():

    history = get_maintenance_history()

    failure_data = predict_failure()

    priority_data = get_maintenance_priority()

    # Convert prediction results into lookup dictionaries
    failure_lookup = {
        item["machine_id"]: item
        for item in failure_data
    }

    priority_lookup = {
        item["machine_id"]: item
        for item in priority_data
    }

    recommendations = []

    for _, record in history.iterrows():

        machine_id = record["machine_id"]

        failure = failure_lookup.get(machine_id)
        priority = priority_lookup.get(machine_id)

        if failure is None or priority is None:
            continue

        risk = float(failure["failure_risk"])

        criticality = priority["criticality"]

        days_since = int(record["days_since_maintenance"])

        downtime = float(record["downtime_hours"])

        maintenance_type = record["maintenance_type"]

        parts_replaced = record["parts_replaced"]

        reasons = []

        # Explain failure risk
        if risk >= 70:
            reasons.append(
                "Machine has a high estimated failure risk."
            )

        elif risk >= 30:
            reasons.append(
                "Machine has a moderate estimated failure risk."
            )

        else:
            reasons.append(
                "Machine currently has a low estimated failure risk."
            )

        # Explain machine criticality
        if criticality == "High":
            reasons.append(
                "Machine has high production criticality."
            )

        # Explain maintenance history
        if days_since >= 60:
            reasons.append(
                "A considerable number of days have passed "
                "since the last maintenance."
            )

        elif days_since >= 30:
            reasons.append(
                "Machine maintenance was performed "
                "more than 30 days ago."
            )

        # Explain previous downtime
        if downtime >= 10:
            reasons.append(
                "Previous maintenance involved significant downtime."
            )

        # Generate recommendation
        if risk >= 70 or (
            criticality == "High" and days_since >= 30
        ):

            recommendation = (
                "Schedule an inspection as a high priority."
            )

            urgency = "High"

        elif risk >= 30 or days_since >= 30:

            recommendation = (
                "Plan a preventive maintenance inspection."
            )

            urgency = "Medium"

        else:

            recommendation = (
                "Continue routine monitoring and scheduled maintenance."
            )

            urgency = "Low"

        recommendations.append({

            "machine_id": machine_id,

            "machine_name": failure["machine_name"],

            "failure_risk": risk,

            "criticality": criticality,

            "maintenance_type": maintenance_type,

            "days_since_maintenance": days_since,

            "previous_downtime_hours": downtime,

            "parts_replaced": parts_replaced,

            "urgency": urgency,

            "recommendation": recommendation,

            "explanation": reasons

        })

    # Show high urgency machines first
    urgency_order = {
        "High": 1,
        "Medium": 2,
        "Low": 3
    }

    recommendations.sort(
        key=lambda item: (
            urgency_order[item["urgency"]],
            -item["failure_risk"]
        )
    )

    return recommendations


if __name__ == "__main__":

    result = get_maintenance_explanations()

    for item in result:
        print(item)
