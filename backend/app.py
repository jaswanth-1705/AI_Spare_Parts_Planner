
from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS

from pathlib import Path
import sys


# ==========================================
# 1. PROJECT CONFIGURATION
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

FRONTEND_DIR = BASE_DIR / "frontend"

# Add ML models directory to Python path
sys.path.insert(0, str(BASE_DIR / "ml_models"))


# ==========================================
# 2. BACKEND IMPORTS
# ==========================================

from database import (
    get_spare_parts,
    get_machines,
    get_maintenance_history
)

from ai_assistant import (
    ask_ai,
    get_project_context
)

from demand_prediction import predict_demand
from failure_prediction import predict_failure
from maintenance_priority import get_maintenance_priority
from reorder_recommendation import get_reorder_recommendations
from maintenance_explanation import get_maintenance_explanations
from machine_spare_parts import get_machine_spare_parts


# ==========================================
# 3. FLASK APPLICATION
# ==========================================

app = Flask(__name__)

CORS(app)


# ==========================================
# 4. FRONTEND ROUTES
# ==========================================

@app.route("/")
def home():

    return jsonify({
        "message": "AI Spare Parts Planner API is running"
    })


@app.route("/dashboard")
def frontend():

    return send_from_directory(
        FRONTEND_DIR,
        "index.html"
    )


@app.route("/<path:filename>")
def frontend_files(filename):

    return send_from_directory(
        FRONTEND_DIR,
        filename
    )


# ==========================================
# 5. DASHBOARD API
# ==========================================

@app.route("/api/dashboard")
def dashboard():

    parts = get_spare_parts()

    machines = get_machines()

    maintenance = get_maintenance_history()

    return jsonify({

        "total_parts": len(parts),

        "total_machines": len(machines),

        "low_stock_items": int(
            (parts["available_stock"] < 10).sum()
        ),

        "maintenance_records": len(maintenance)

    })


# ==========================================
# 6. INVENTORY API
# ==========================================

@app.route("/api/inventory")
def inventory():

    parts = get_spare_parts()

    return jsonify(
        parts.to_dict(orient="records")
    )


# ==========================================
# 7. DEMAND PREDICTION API
# ==========================================

@app.route("/api/demand")
def demand():

    return jsonify(
        predict_demand()
    )


# ==========================================
# 8. FAILURE RISK API
# ==========================================

@app.route("/api/failure-risk")
def failure_risk():

    return jsonify(
        predict_failure()
    )


# ==========================================
# 9. MAINTENANCE PRIORITY API
# ==========================================

@app.route("/api/maintenance-priority")
def maintenance_priority():

    return jsonify(
        get_maintenance_priority()
    )


# ==========================================
# 10. REORDER RECOMMENDATION API
# ==========================================

@app.route("/api/reorder-recommendations")
def reorder_recommendations():

    return jsonify(
        get_reorder_recommendations()
    )


# ==========================================
# 11. MAINTENANCE EXPLANATION API
# ==========================================

@app.route("/api/maintenance-explanations")
def maintenance_explanations():

    return jsonify(
        get_maintenance_explanations()
    )


# ==========================================
# 12. MACHINE SPARE PARTS API
# ==========================================

@app.route("/api/machine-spare-parts")
def machine_spare_parts():

    return jsonify(
        get_machine_spare_parts()
    )


# ==========================================
# 13. MOCK AI ASSISTANT API
# ==========================================

@app.route("/api/ai-assistant", methods=["POST"])
def ai_assistant():

    try:

        # Get JSON request
        data = request.get_json(silent=True) or {}

        question = data.get("question", "")

        # Validate question
        if not isinstance(question, str) or not question.strip():

            return jsonify({
                "error": "Please enter a question."
            }), 400

        if len(question) > 1000:

            return jsonify({
                "error": "Question must be under 1000 characters."
            }), 400

        # Load project datasets
        project_context = get_project_context()

        # Generate mock assistant response
        answer = ask_ai(
            question,
            project_context
        )

        # Return response
        return jsonify({

            "answer": answer,

            "mode": "mock"

        })

    except Exception as e:

        print("AI Assistant Error:", str(e))

        return jsonify({

            "error": "Unable to process your question."

        }), 500


# ==========================================
# 14. RUN APPLICATION
# ==========================================

if __name__ == "__main__":

    app.run(
        debug=True,
        port=5000
    )
