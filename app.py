from flask import Flask, render_template, request, jsonify
import database

app = Flask(__name__)

@app.route("/")
def root():
    return render_template("index.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        print(f"Username: {username}, Password: {password}")
        return f"<h2>Received → username: {username}</h2>"
    return render_template("index.html")


@app.route("/dashboard")
def dashboard():
    # ensure DB and seed data exist
    database.create_tables()
    database.seed_demo_data()

    courses = database.get_courses()
    return render_template("dashboard.html", courses=courses)


@app.route("/course/<int:course_id>/students")
def course_students(course_id):
    students = database.get_students_for_course(course_id)
    print(f"Course {course_id} -> {len(students)} students")
    return jsonify([dict(row) for row in students])


if __name__ == "__main__":
    app.run(debug=True)