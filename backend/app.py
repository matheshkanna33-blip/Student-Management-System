from flask import Flask, render_template, jsonify, request

app = Flask(__name__)

# Mock database store
students_db = [
    {"id": 1, "name": "John Doe", "roll": "CS2026-001", "department": "Computer Science", "year": "4th Year"},
    {"id": 2, "name": "Emma Watson", "roll": "EE2026-014", "department": "Electrical Engineering", "year": "3rd Year"},
    {"id": 3, "name": "Michael Brown", "roll": "ME2026-033", "department": "Mechanical Engineering", "year": "2nd Year"},
    {"id": 4, "name": "Sophia Martinez", "roll": "CE2026-008", "department": "Civil Engineering", "year": "1st Year"}
]

# --- HTML Page Routes ---

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

@app.route('/students-page')
def students_page():
    return render_template('students.html')

@app.route('/attendance')
def attendance():
    return render_template('attendance.html')

@app.route('/profile')
def profile():
    return render_template('profile.html')

# --- REST API Endpoints ---

@app.route('/api/students', methods=['GET'])
def get_students():
    return jsonify(students_db)

@app.route('/api/students', methods=['POST'])
def add_student():
    data = request.json or {}
    if not data.get("name") or not data.get("roll"):
        return jsonify({"error": "Missing required fields"}), 400
        
    new_student = {
        "id": len(students_db) + 1 if len(students_db) > 0 else 1,
        "name": data.get("name"),
        "roll": data.get("roll"),
        "department": data.get("department", "Computer Science"),
        "year": data.get("year", "1st Year")
    }
    students_db.append(new_student)
    return jsonify(new_student), 201

@app.route('/api/students/<int:student_id>', methods=['PUT'])
def update_student(student_id):
    data = request.json or {}
    for student in students_db:
        if student['id'] == student_id:
            student['name'] = data.get('name', student['name'])
            student['roll'] = data.get('roll', student['roll'])
            student['department'] = data.get('department', student['department'])
            student['year'] = data.get('year', student['year'])
            return jsonify(student)
    return jsonify({"error": "Student not found"}), 404

@app.route('/api/students/<int:student_id>', methods=['DELETE'])
def delete_student(student_id):
    global students_db
    students_db = [s for s in students_db if s['id'] != student_id]
    return jsonify({"success": True})

if __name__ == '__main__':
    app.run(debug=True, port=5000)