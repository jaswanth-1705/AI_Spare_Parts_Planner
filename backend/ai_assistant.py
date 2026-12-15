
import pandas as pd
from pathlib import Path


# ==========================================
# 1. PROJECT CONFIGURATION
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent
DATASET_DIR = BASE_DIR / "dataset"


# ==========================================
# 2. LOAD PROJECT DATA
# ==========================================

def get_project_context():

    files = {
        "inventory": "spare_parts.csv",
        "machines": "machine_data.csv",
        "maintenance_history": "maintenance_history.csv",
        "production": "production_data.csv"
    }

    context = {}

    for key, filename in files.items():

        file_path = DATASET_DIR / filename

        if not file_path.exists():
            raise FileNotFoundError(
                f"Dataset not found: {filename}"
            )

        df = pd.read_csv(file_path)

        context[key] = df

    return context


# ==========================================
# 3. MOCK AI ASSISTANT
# ==========================================

def ask_ai(question, project_context):

    if not isinstance(question, str) or not question.strip():
        return "Please enter a question."

    question = question.lower().strip()

    inventory = project_context["inventory"]
    machines = project_context["machines"]
    history = project_context["maintenance_history"]
    production = project_context["production"]

    # --------------------------------------
    # LOW STOCK
    # --------------------------------------

    if "low stock" in question or "shortage" in question:

        low_stock = inventory[
            inventory["available_stock"]
            < inventory["monthly_usage"]
        ]

        if low_stock.empty:
            return "No low-stock spare parts found."

        answer = "Spare parts with low stock:\n\n"

        for _, part in low_stock.iterrows():

            answer += (
                f"Part: {part['part_name']}\n"
                f"Available Stock: {part['available_stock']}\n"
                f"Monthly Usage: {part['monthly_usage']}\n"
                f"Lead Time: {part['lead_time_days']} days\n\n"
            )

        return answer

    # --------------------------------------
    # ALL INVENTORY
    # --------------------------------------

    if any(word in question for word in [
        "inventory", "all spare parts", "stock details"
    ]):

        answer = "Spare Parts Inventory:\n\n"

        for _, part in inventory.iterrows():

            answer += (
                f"{part['part_name']} - "
                f"Stock: {part['available_stock']}, "
                f"Monthly Usage: {part['monthly_usage']}\n"
            )

        return answer

    # --------------------------------------
    # MACHINE INFORMATION
    # --------------------------------------

    if "machine" in question:

        answer = "Machine Information:\n\n"

        for _, machine in machines.iterrows():

            answer += (
                f"Machine ID: {machine['machine_id']}\n"
                f"Machine Name: {machine['machine_name']}\n"
                f"Operating Hours: {machine['operating_hours']}\n\n"
            )

        return answer

    # --------------------------------------
    # MAINTENANCE HISTORY
    # --------------------------------------

    if "maintenance" in question or "repair" in question:

        answer = "Maintenance History:\n\n"

        for _, record in history.iterrows():

            answer += (
                f"Maintenance ID: {record['maintenance_id']}\n"
                f"Machine ID: {record['machine_id']}\n"
                f"Type: {record['maintenance_type']}\n"
                f"Downtime: {record['downtime_hours']} hours\n\n"
            )

        return answer

    # --------------------------------------
    # PRODUCTION INFORMATION
    # --------------------------------------

    if "production" in question or "demand" in question:

        answer = "Production Information:\n\n"

        for _, record in production.iterrows():

            answer += str(record.to_dict()) + "\n"

        return answer

    # --------------------------------------
    # INDIVIDUAL PART SEARCH
    # --------------------------------------

    for _, part in inventory.iterrows():

        part_name = str(part["part_name"]).lower()

        if part_name in question:

            return (
                f"Spare Part: {part['part_name']}\n"
                f"Part ID: {part['part_id']}\n"
                f"Category: {part['category']}\n"
                f"Available Stock: {part['available_stock']}\n"
                f"Monthly Usage: {part['monthly_usage']}\n"
                f"Unit Price: {part['unit_price']}\n"
                f"Lead Time: {part['lead_time_days']} days"
            )

    return (
        "I can currently answer questions about:\n"
        "- Low stock spare parts\n"
        "- Inventory details\n"
        "- Individual spare parts\n"
        "- Machine information\n"
        "- Maintenance history\n"
        "- Production and demand\n\n"
        "Please try asking one of these questions."
    )


# ==========================================
# 4. LOCAL TESTING
# ==========================================

if __name__ == "__main__":

    print("Loading project datasets...")

    context = get_project_context()

    print("Datasets loaded successfully!")

    print("\nAI Spare Parts Assistant (Mock Mode)")
    print("Type 'exit' to stop.\n")

    while True:

        question = input("You: ")

        if question.lower().strip() == "exit":
            print("Assistant: Goodbye!")
            break

        answer = ask_ai(question, context)

        print("\nAssistant:")
        print(answer)
        print()
