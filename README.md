# AI Spare Parts Planner

An AI-assisted spare parts inventory and predictive maintenance planning system designed to help monitor machine health, analyze spare parts availability, and support maintenance decisions.

## Project Overview

The AI Spare Parts Planner combines inventory analysis, machine failure-risk assessment, demand prediction, and maintenance planning in one dashboard.

It helps users:
- Monitor spare parts inventory.
- Identify parts with low stock.
- Estimate spare parts demand.
- Analyze machine failure risk.
- Generate reorder recommendations.
- Prioritize maintenance activities.
- View machine-wise spare parts information.
- Ask questions through a rule-based assistant.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend logic and analytics |
| Flask | REST API development |
| Pandas | Dataset processing |
| HTML | Webpage structure |
| CSS | Dashboard styling |
| JavaScript | Frontend functionality |
| Chart.js | Data visualization |
| CSV | Dataset storage |

## Project Structure

```text
AI_Spare_Parts_Planner/
│
├── backend/
│   ├── app.py
│   ├── database.py
│   ├── ai_assistant.py
│   └── requirements.txt
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── ml_models/
│   ├── demand_prediction.py
│   ├── failure_prediction.py
│   ├── maintenance_priority.py
│   ├── reorder_recommendation.py
│   ├── maintenance_explanation.py
│   └── machine_spare_parts.py
│
├── dataset/
│   ├── spare_parts.csv
│   ├── machine_data.csv
│   ├── maintenance_history.csv
│   └── production_data.csv
│
├── .gitignore
├── .env
└── README.md
```

## Main Features

### 1. Dashboard Overview
Displays important inventory and machine maintenance indicators.

### 2. Inventory Management
Displays spare part stock, monthly usage, unit price, and supplier lead time.

### 3. Demand Prediction
Analyzes historical production and usage data to estimate spare parts demand.

### 4. Failure Risk Analysis
Calculates machine failure-risk scores using available machine and maintenance data.

### 5. Reorder Recommendations
Identifies spare parts that may require replenishment based on stock and usage.

### 6. Maintenance Priority Planner
Assigns priority scores to machines to help organize maintenance activities.

### 7. Maintenance Explanations
Provides explanations for maintenance recommendations.

### 8. Machine-wise Spare Parts Analysis
Displays spare parts associated with individual machines based on historical records.

### 9. AI Assistant
Provides dataset-based answers to supported inventory, machine, maintenance, and production questions using a rule-based implementation.

## Installation and Execution

### Prerequisites
- Python 3.x
- Git
- Visual Studio Code (recommended)

### Step 1: Clone the repository

```bash
git clone https://github.com/jaswanth-1705/AI_Spare_Parts_Planner.git
```

### Step 2: Open the project

```bash
cd AI_Spare_Parts_Planner
```

### Step 3: Create a virtual environment

```bash
python -m venv venv
```

### Step 4: Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 5: Install dependencies

```powershell
pip install -r backend/requirements.txt
```

### Step 6: Run the Flask application

```bash
python backend/app.py
```

### Step 7: Open the dashboard

Visit:

http://127.0.0.1:5000/dashboard

## API Endpoints

| Endpoint | Description |
|---|---|
| `/api/dashboard` | Dashboard statistics |
| `/api/inventory` | Inventory information |
| `/api/demand` | Demand analysis |
| `/api/failure-risk` | Machine failure-risk analysis |
| `/api/maintenance-priority` | Maintenance priority |
| `/api/reorder-recommendations` | Reorder suggestions |
| `/api/maintenance-explanations` | Maintenance explanations |
| `/api/machine-spare-parts` | Machine-wise spare parts |
| `/api/ai-assistant` | Rule-based assistant |

## Datasets

The project uses four CSV datasets:

- `spare_parts.csv` – spare part inventory information.
- `machine_data.csv` – machine information.
- `maintenance_history.csv` – historical maintenance records.
- `production_data.csv` – production information.

## Current Limitations

- The current implementation uses prepared datasets rather than live industrial sensor data.
- Risk scores and recommendations are prototype estimates, not validated industrial predictions.
- The AI assistant currently uses predefined rules rather than a generative AI model.
- Predictions should be validated with real operational data before industrial deployment.

## Future Enhancements

- Integrate machine IoT sensors for real-time monitoring.
- Train and evaluate machine learning models using larger datasets.
- Add user authentication and role-based access.
- Integrate a relational database.
- Develop advanced demand forecasting.
- Integrate supplier and purchase-order management.

## Author

**Jaswanth Reddy**

GitHub: https://github.com/jaswanth-1705

## License

This project is currently available as a learning and development project. A formal license can be added if the project is distributed publicly.
## Dashboard Screenshots

### Dashboard Overview
![Dashboard](screenshots/dashboard.png)

### AI Analytics
![Analytics](screenshots/analytics.png)

### Inventory Management
![Inventory](screenshots/inventory.png)

### Reorder Recommendations
![Reorder](screenshots/reorder.png)

### Machine Health
![Machine Health](screenshots/machine-health.png)

### Maintenance Priority Planner
![Maintenance](screenshots/maintenance.png)

### AI Assistant
![AI Assistant](screenshots/ai-assistant.png)
