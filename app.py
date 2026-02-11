from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# -------------------- MODELS --------------------

class Member(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    role = db.Column(db.String(100))

class Referral(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    description = db.Column(db.String(200))
    status = db.Column(db.String(20), default='open')

class Meeting(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100))
    date = db.Column(db.String(50))
    time = db.Column(db.String(50))

class Event(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100))
    date = db.Column(db.String(50))
    registered = db.Column(db.Boolean, default=False)

class Revenue(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    month = db.Column(db.String(50))
    amount = db.Column(db.Integer)

class Attendance(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    member = db.Column(db.String(100))
    status = db.Column(db.String(20))

class Testimonial(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    designation = db.Column(db.String(100))
    message = db.Column(db.String(300))

class Contact(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    email = db.Column(db.String(100))
    subject = db.Column(db.String(100))
    message = db.Column(db.String(300))

# -------------------- MEMBERS --------------------

@app.route('/api/members', methods=['GET', 'POST'])
def members():
    if request.method == 'POST':
        data = request.json
        new_member = Member(name=data['name'], role=data['role'])
        db.session.add(new_member)
        db.session.commit()
        return jsonify({'message': 'Member added'})
    members = Member.query.all()
    return jsonify([{'id': m.id, 'name': m.name, 'role': m.role} for m in members])

# -------------------- REFERRALS --------------------

@app.route('/api/referrals', methods=['GET', 'POST'])
def referrals():
    if request.method == 'POST':
        data = request.json
        new_ref = Referral(name=data['name'], description=data['description'])
        db.session.add(new_ref)
        db.session.commit()
        return jsonify({'message': 'Referral added'})
    referrals = Referral.query.all()
    return jsonify([{'id': r.id, 'name': r.name, 'description': r.description, 'status': r.status} for r in referrals])

@app.route('/api/referrals/<int:id>', methods=['PUT', 'DELETE'])
def referral_action(id):
    referral = Referral.query.get(id)
    if not referral:
        return jsonify({'error': 'Not found'}), 404

    if request.method == 'PUT':
        data = request.json
        referral.status = data['status']
        db.session.commit()
        return jsonify({'message': 'Status updated'})

    db.session.delete(referral)
    db.session.commit()
    return jsonify({'message': 'Deleted'})

# -------------------- MEETINGS --------------------

@app.route('/api/meetings', methods=['GET', 'POST'])
def meetings():
    if request.method == 'POST':
        data = request.json
        new_meeting = Meeting(title=data['title'], date=data['date'], time=data['time'])
        db.session.add(new_meeting)
        db.session.commit()
        return jsonify({'message': 'Meeting added'})
    meetings = Meeting.query.all()
    return jsonify([{'id': m.id, 'title': m.title, 'date': m.date, 'time': m.time} for m in meetings])

@app.route('/api/meetings/<int:id>', methods=['DELETE'])
def delete_meeting(id):
    meeting = Meeting.query.get(id)
    if not meeting:
        return jsonify({'error': 'Not found'}), 404
    db.session.delete(meeting)
    db.session.commit()
    return jsonify({'message': 'Deleted'})

# -------------------- EVENTS --------------------

@app.route('/api/events', methods=['GET', 'POST'])
def events():
    if request.method == 'POST':
        data = request.json
        new_event = Event(title=data['title'], date=data['date'])
        db.session.add(new_event)
        db.session.commit()
        return jsonify({'message': 'Event added'})
    events = Event.query.all()
    return jsonify([{'id': e.id, 'title': e.title, 'date': e.date, 'registered': e.registered} for e in events])

@app.route('/api/events/<int:id>', methods=['PUT', 'DELETE'])
def event_action(id):
    event = Event.query.get(id)
    if not event:
        return jsonify({'error': 'Not found'}), 404

    if request.method == 'PUT':
        data = request.json
        event.registered = data['registered']
        db.session.commit()
        return jsonify({'message': 'Updated'})

    db.session.delete(event)
    db.session.commit()
    return jsonify({'message': 'Deleted'})

# -------------------- REVENUE --------------------

@app.route('/api/revenue', methods=['GET', 'POST'])
def revenue():
    if request.method == 'POST':
        data = request.json
        new_rev = Revenue(month=data['month'], amount=data['amount'])
        db.session.add(new_rev)
        db.session.commit()
        return jsonify({'message': 'Revenue added'})
    revenue = Revenue.query.all()
    return jsonify([{'id': r.id, 'month': r.month, 'amount': r.amount} for r in revenue])

# ================== ATTENDANCE ==================

attendance_data = []
attendance_id = 1

@app.route('/api/attendance', methods=['GET', 'POST'])
def attendance():
    global attendance_id

    if request.method == 'GET':
        return jsonify(attendance_data)

    if request.method == 'POST':
        data = request.json

        new_record = {
            "id": attendance_id,
            "name": data.get("name"),
            "date": data.get("date"),
            "status": data.get("status")
        }

        attendance_data.append(new_record)
        attendance_id += 1

        return jsonify(new_record), 201


@app.route('/api/attendance/<int:id>', methods=['DELETE'])
def delete_attendance(id):
    global attendance_data
    attendance_data = [a for a in attendance_data if a["id"] != id]
    return jsonify({"message": "Deleted"})
# -------------------- TESTIMONIALS --------------------

@app.route('/api/testimonials', methods=['GET', 'POST'])
def testimonials():
    if request.method == 'POST':
        data = request.json
        new_test = Testimonial(name=data['name'], designation=data['designation'], message=data['message'])
        db.session.add(new_test)
        db.session.commit()
        return jsonify({'message': 'Testimonial added'})
    tests = Testimonial.query.all()
    return jsonify([{'id': t.id, 'name': t.name, 'designation': t.designation, 'message': t.message} for t in tests])

# ================== CONTACT ==================

contact_data = []
contact_id = 1

@app.route('/api/contact', methods=['GET', 'POST'])
def contact():
    global contact_id

    if request.method == 'GET':
        return jsonify(contact_data)

    if request.method == 'POST':
        data = request.json

        new_message = {
            "id": contact_id,
            "full_name": data.get("full_name"),
            "email": data.get("email"),
            "phone": data.get("phone"),
            "subject": data.get("subject"),
            "message": data.get("message")
        }

        contact_data.append(new_message)
        contact_id += 1

        return jsonify(new_message), 201
# -------------------- INIT --------------------

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)