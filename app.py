from flask import Flask, request, jsonify
from flask_cors import CORS
from call_agent import make_call
from database import save_call

app = Flask(__name__)
CORS(app)   # ✅ frontend ↔ backend fix

# ✅ Root route (404 problem fix)
@app.route("/")
def home():
    return "AI Appointment Backend is running OK"

# ✅ Booking route
@app.route("/book", methods=["POST"])
def book():
    try:
        data = request.get_json()

        name = data.get("name")
        phone = data.get("phone")
        purpose = data.get("purpose")

        # ✅ Validation
        if not name or not phone or not purpose:
            return jsonify({"error": "Missing name / phone / purpose"}), 400

        # ✅ Call VAPI
        call_id = make_call(name, phone, purpose)

        if not call_id or call_id == "NO_CALL_ID":
            return jsonify({"error": "Call failed"}), 500

        # ✅ Save to DB
        save_call(data, call_id)

        return jsonify({
            "message": "Calling user now!",
            "call_id": call_id
        })

    except Exception as e:
        print("ERROR:", e)
        return jsonify({"error": "Server error"}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
