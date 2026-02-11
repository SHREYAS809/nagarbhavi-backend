from flask import Flask, request, jsonify
from flask_cors import CORS
import os

app = Flask(__name__)
CORS(app)

# ===============================
# In-Memory Storage (For Demo)
# ===============================

revenue_data = []
referral_data = []
attendance_data = []
event_data = []
member_data = []
meeting_data = []
testimonial_data = []
contact_data = []

id_counter = {
    "revenue": 1,
    "referral": 1,
    "attendance": 1,
    "event": 1,
    "member": 1,
    "meeting": 1,
    "testimonial": 1,
    "contact": 1
}

# ===============================
# ROOT ROUTE
# ===============================

@app.route("/")
def home():
    return "Backend is running successfully!"

# ===============================
# REVENUE
# ===============================

@app.route("/api/revenue", methods=["GET", "POST"])
def revenue():
    if request.method == "GET":
        return jsonify(revenue_data)

    data = request.json
    new_item = {
        "id": id_counter["revenue"],
        "month": data.get("month"),
        "amount": data.get("amount", 0)
    }
    revenue_data.append(new_item)
    id_counter["revenue"] += 1
    return jsonify(new_item)

# ===============================
# REFERRALS
# ===============================

@app.route("/api/referrals", methods=["GET", "POST"])
def referrals():
    if request.method == "GET":
        return jsonify(referral_data)

    data = request.json
    new_item = {
        "id": id_counter["referral"],
        "name": data.get("name"),
        "status": data.get("status", "open")
    }
    referral_data.append(new_item)
    id_counter["referral"] += 1
    return jsonify(new_item)

# ===============================
# ATTENDANCE
# ===============================

@app.route("/api/attendance", methods=["GET", "POST"])
def attendance():
    if request.method == "GET":
        return jsonify(attendance_data)

    data = request.json
    new_item = {
        "id": id_counter["attendance"],
        "name": data.get("name"),
        "date": data.get("date"),
        "status": data.get("status", "present")
    }
    attendance_data.append(new_item)
    id_counter["attendance"] += 1
    return jsonify(new_item)

# ===============================
# EVENTS
# ===============================

@app.route("/api/events", methods=["GET", "POST"])
def events():
    if request.method == "GET":
        return jsonify(event_data)

    data = request.json
    new_item = {
        "id": id_counter["event"],
        "title": data.get("title"),
        "date": data.get("date"),
        "registered": data.get("registered", False)
    }
    event_data.append(new_item)
    id_counter["event"] += 1
    return jsonify(new_item)

# ===============================
# MEMBERS
# ===============================

@app.route("/api/members", methods=["GET", "POST"])
def members():
    if request.method == "GET":
        return jsonify(member_data)

    data = request.json
    new_item = {
        "id": id_counter["member"],
        "name": data.get("name"),
        "email": data.get("email")
    }
    member_data.append(new_item)
    id_counter["member"] += 1
    return jsonify(new_item)

# ===============================
# MEETINGS
# ===============================

@app.route("/api/meetings", methods=["GET", "POST"])
def meetings():
    if request.method == "GET":
        return jsonify(meeting_data)

    data = request.json
    new_item = {
        "id": id_counter["meeting"],
        "title": data.get("title"),
        "date": data.get("date")
    }
    meeting_data.append(new_item)
    id_counter["meeting"] += 1
    return jsonify(new_item)

# ===============================
# TESTIMONIALS
# ===============================

@app.route("/api/testimonials", methods=["GET", "POST"])
def testimonials():
    if request.method == "GET":
        return jsonify(testimonial_data)

    data = request.json
    new_item = {
        "id": id_counter["testimonial"],
        "name": data.get("name"),
        "message": data.get("message")
    }
    testimonial_data.append(new_item)
    id_counter["testimonial"] += 1
    return jsonify(new_item)

# ===============================
# CONTACT
# ===============================

@app.route("/api/contact", methods=["GET", "POST"])
def contact():
    if request.method == "GET":
        return jsonify(contact_data)

    data = request.json
    new_item = {
        "id": id_counter["contact"],
        "full_name": data.get("full_name"),
        "email": data.get("email"),
        "message": data.get("message")
    }
    contact_data.append(new_item)
    id_counter["contact"] += 1
    return jsonify(new_item)

# ===============================
# RENDER PORT BINDING FIX
# ===============================

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)