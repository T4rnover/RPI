from flask import Flask, jsonify, request
import json
import os
from datetime import datetime
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

DATA_FILE = "courses.json"

VALID_STATUSES = [
    "Not Started",
    "In Progress",
    "Completed"
]


def load_courses():
    """Load courses from JSON file."""
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, "w") as f:
            json.dump([], f)
        return []

    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return []


def save_courses(courses):
    """Save courses to JSON file."""
    with open(DATA_FILE, "w") as f:
        json.dump(courses, f, indent=2)


def get_next_id(courses):
    """Generate the next course ID."""
    if not courses:
        return 1
    return max(course["id"] for course in courses) + 1


@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to CodeCraftHub API"
    })


@app.route("/api/courses", methods=["GET"])
def get_courses():
    courses = load_courses()
    return jsonify(courses), 200


@app.route("/api/courses/<int:course_id>", methods=["GET"])
def get_course(course_id):
    courses = load_courses()

    for course in courses:
        if course["id"] == course_id:
            return jsonify(course), 200

    return jsonify({
        "error": "Course not found"
    }), 404


@app.route("/api/courses", methods=["POST"])
def create_course():
    data = request.get_json()

    required_fields = [
        "name",
        "description",
        "target_date",
        "status"
    ]

    for field in required_fields:
        if field not in data:
            return jsonify({
                "error": f"Missing field: {field}"
            }), 400

    if data["status"] not in VALID_STATUSES:
        return jsonify({
            "error": "Invalid status"
        }), 400

    courses = load_courses()

    new_course = {
        "id": get_next_id(courses),
        "name": data["name"],
        "description": data["description"],
        "target_date": data["target_date"],
        "status": data["status"],
        "created_at": datetime.now().isoformat()
    }

    courses.append(new_course)
    save_courses(courses)

    return jsonify(new_course), 201


@app.route("/api/courses/<int:course_id>", methods=["PUT"])
def update_course(course_id):
    data = request.get_json()
    courses = load_courses()

    for course in courses:
        if course["id"] == course_id:

            course["name"] = data.get(
                "name",
                course["name"]
            )

            course["description"] = data.get(
                "description",
                course["description"]
            )

            course["target_date"] = data.get(
                "target_date",
                course["target_date"]
            )

            if "status" in data:
                if data["status"] not in VALID_STATUSES:
                    return jsonify({
                        "error": "Invalid status"
                    }), 400

                course["status"] = data["status"]

            save_courses(courses)

            return jsonify(course), 200

    return jsonify({
        "error": "Course not found"
    }), 404


@app.route("/api/courses/<int:course_id>", methods=["DELETE"])
def delete_course(course_id):
    courses = load_courses()

    for course in courses:
        if course["id"] == course_id:

            courses.remove(course)
            save_courses(courses)

            return jsonify({
                "message": "Course deleted successfully"
            }), 200

    return jsonify({
        "error": "Course not found"
    }), 404


if __name__ == "__main__":
    app.run(debug=True)