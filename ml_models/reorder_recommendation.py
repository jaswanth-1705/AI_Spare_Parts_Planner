
import pandas as pd
from pathlib import Path
from math import ceil

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Dataset location
DATASET_PATH = BASE_DIR / "dataset" / "spare_parts.csv"


def get_reorder_recommendations():

    # Read spare parts data
    data = pd.read_csv(DATASET_PATH)

    recommendations = []

    for _, row in data.iterrows():

        part_id = row["part_id"]
        part_name = row["part_name"]

        stock = int(row["available_stock"])
        monthly_usage = float(row["monthly_usage"])
        lead_time = int(row["lead_time_days"])

        # Calculate average daily usage
        daily_usage = monthly_usage / 30

        # Handle parts with no usage
        if daily_usage <= 0:
            continue

        # Keep 7 days of safety stock
        safety_days = 7

        # Calculate reorder point
        reorder_point = ceil(
            daily_usage * (lead_time + safety_days)
        )

        # Target stock: lead time + next 30 days
        target_stock = ceil(
            daily_usage * (lead_time + 30)
        )

        # Calculate days of stock remaining
        days_of_stock = stock / daily_usage

        # Calculate suggested order quantity
        if stock <= reorder_point:

            order_quantity = max(
                0,
                target_stock - stock
            )

            status = "Reorder Required"

            reason = (
                "Stock may run low before the next "
                "replenishment arrives."
            )

        else:

            order_quantity = 0
            status = "Sufficient Stock"
            reason = "Current stock covers the estimated requirement."

        recommendations.append({

            "part_id": part_id,
            "part_name": part_name,
            "available_stock": stock,
            "monthly_usage": monthly_usage,
            "lead_time_days": lead_time,
            "days_of_stock": round(days_of_stock, 1),
            "reorder_point": reorder_point,
            "suggested_order_quantity": order_quantity,
            "status": status,
            "reason": reason

        })

    return recommendations


if __name__ == "__main__":
    result = get_reorder_recommendations()

    for item in result:
        print(item)
