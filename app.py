from flask import Flask, jsonify, request

app = Flask(__name__)

# Temporary list simulating a Student database
students = [
    {"id": 1, "name": "Aysel Mammadova", "email": "aysel@example.com"},
    {"id": 2, "name": "Murad Ali", "email": "murad@example.com"},
]
next_id = 3


def find_student(student_id):
    return next((s for s in students if s["id"] == student_id), None)


@app.route("/students", methods=["GET"])
def get_students():
    return jsonify(students), 200


@app.route("/students/<int:student_id>", methods=["GET"])
def get_student(student_id):
    student = find_student(student_id)
    if student is None:
        return jsonify({"error": "Student not found"}), 404
    return jsonify(student), 200


@app.route("/students", methods=["POST"])
def create_student():
    global next_id
    data = request.get_json(silent=True) or {}
    name = data.get("name")
    email = data.get("email")

    if not name or not email:
        return jsonify({"error": "Both 'name' and 'email' are required"}), 400

    student = {"id": next_id, "name": name, "email": email}
    next_id += 1
    students.append(student)
    return jsonify(student), 201


@app.route("/students/<int:student_id>", methods=["PUT"])
def update_student(student_id):
    student = find_student(student_id)
    if student is None:
        return jsonify({"error": "Student not found"}), 404

    data = request.get_json(silent=True) or {}
    if "name" in data and data["name"]:
        student["name"] = data["name"]
    if "email" in data and data["email"]:
        student["email"] = data["email"]

    return jsonify(student), 200


@app.route("/students/<int:student_id>", methods=["DELETE"])
def delete_student(student_id):
    student = find_student(student_id)
    if student is None:
        return jsonify({"error": "Student not found"}), 404

    students.remove(student)
    return jsonify({"message": f"Student {student_id} deleted"}), 200


if __name__ == "__main__":
    app.run(debug=True, port=5000)