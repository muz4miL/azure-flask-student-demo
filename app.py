import os
from flask import Flask, flash, jsonify, redirect, render_template, request, url_for

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "dev-secret-key-change-in-production")

# In-memory sample student records (resets when the server restarts)
students = [
    {
        "id": "STU-101",
        "name": "Aarav Patel",
        "program": "B.S. Computer Science",
        "semester": 5,
    },
    {
        "id": "STU-102",
        "name": "Maya Lin",
        "program": "B.S. Software Engineering",
        "semester": 3,
    },
    {
        "id": "STU-103",
        "name": "Liam O'Connor",
        "program": "B.S. Data Science",
        "semester": 6,
    },
    {
        "id": "STU-104",
        "name": "Zainab Ahmed",
        "program": "B.S. Cloud Computing",
        "semester": 4,
    },
]


def _dashboard_context(form_data=None):
    """Build template context with current student records and summary stats."""
    total_students = len(students)
    unique_programs = len({s["program"].strip().lower() for s in students})
    avg_semester = (
        round(sum(s["semester"] for s in students) / total_students, 1)
        if total_students
        else 0
    )
    return {
        "students": students,
        "total_students": total_students,
        "unique_programs": unique_programs,
        "avg_semester": avg_semester,
        "form_data": form_data or {},
    }


@app.route("/", methods=["GET"])
def index():
    """Render the Student Management dashboard."""
    return render_template("index.html", **_dashboard_context())


@app.route("/add", methods=["POST"])
def add_student():
    """Validate form input and append a new student to the in-memory list."""
    student_id = request.form.get("id", "").strip()
    name = request.form.get("name", "").strip()
    program = request.form.get("program", "").strip()
    semester_raw = request.form.get("semester", "").strip()

    form_data = {
        "id": student_id,
        "name": name,
        "program": program,
        "semester": semester_raw,
    }

    if not student_id or not name or not program or not semester_raw:
        flash("All fields (ID, Name, Program, and Semester) are required.", "error")
        return render_template("index.html", **_dashboard_context(form_data)), 400

    try:
        semester = int(semester_raw)
    except ValueError:
        flash("Semester must be a whole number between 1 and 12.", "error")
        return render_template("index.html", **_dashboard_context(form_data)), 400

    if semester < 1 or semester > 12:
        flash("Semester must be between 1 and 12.", "error")
        return render_template("index.html", **_dashboard_context(form_data)), 400

    if any(s["id"].lower() == student_id.lower() for s in students):
        flash(
            f"Student ID '{student_id}' already exists. Please use a unique ID.",
            "error",
        )
        return render_template("index.html", **_dashboard_context(form_data)), 400

    students.append(
        {
            "id": student_id,
            "name": name,
            "program": program,
            "semester": semester,
        }
    )
    flash(f"Added student '{name}' ({student_id}) successfully.", "success")
    return redirect(url_for("index"))


@app.route("/health", methods=["GET"])
def health():
    """Health check endpoint for monitoring and Azure App Service probes."""
    return (
        jsonify(
            {
                "status": "healthy",
                "app": "Azure Flask Student Demo",
                "student_count": len(students),
            }
        ),
        200,
    )


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    debug = os.environ.get("FLASK_DEBUG", "false").lower() == "true"
    app.run(host="0.0.0.0", port=port, debug=debug)
