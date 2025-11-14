import sqlite3, os

DB_NAME = "attendance.db"


def get_connection():
    """Open or create the SQLite database in the same folder as this file."""
    path = os.path.join(os.path.dirname(__file__), DB_NAME)
    print(f"👉 Using database at: {path}")
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    return conn


def create_tables():
    """Create all tables if they don't exist."""
    conn = get_connection()
    c = conn.cursor()

    # Courses table
    c.execute("""
    CREATE TABLE IF NOT EXISTS courses(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        course_name TEXT NOT NULL UNIQUE
    )""")

    # Students table
    c.execute("""
    CREATE TABLE IF NOT EXISTS students(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_name TEXT NOT NULL
    )""")

    # Mapping (many-to-many)
    c.execute("""
    CREATE TABLE IF NOT EXISTS course_students(
        course_id INTEGER,
        student_id INTEGER,
        FOREIGN KEY(course_id) REFERENCES courses(id),
        FOREIGN KEY(student_id) REFERENCES students(id)
    )""")

    conn.commit()
    conn.close()


def seed_demo_data():
    """Optional: seed with example data if tables are empty."""
    conn = get_connection()
    c = conn.cursor()

    # check if already populated
    course_count = c.execute("SELECT COUNT(*) FROM courses").fetchone()[0]
    if course_count > 0:
        conn.close()
        return

    print("🌱 Seeding demo courses and students…")
    courses = ["Mathematics", "Physics", "Computer Science", "Biology", "English Literature"]
    students = [
        "Imran A.","Ali M.","Sara K.","Noor H.","Rehan S.","Zara T.","Omar F.","Hina R.",
        "Usman B.","Fatima L.","Bilal Y.","Ayesha Z.","Nida Q.","Kamil J.",
        "Farah P.","Ibrahim D.","Tariq W.","Nadia H.","Sami K.","Leena C."
    ]

    for name in courses:
        c.execute("INSERT INTO courses(course_name) VALUES (?)", (name,))
    for name in students:
        c.execute("INSERT INTO students(student_name) VALUES (?)", (name,))

    # simple mapping
    mappings = [
        # Math
        (1,1),(1,2),(1,3),(1,4),(1,5),(1,6),(1,7),(1,8),
        # Physics
        (2,2),(2,4),(2,6),(2,8),(2,10),(2,12),(2,13),
        # Computer Science
        (3,1),(3,3),(3,5),(3,7),(3,9),(3,11),(3,14),(3,15),(3,16),
        # Biology
        (4,8),(4,9),(4,10),(4,14),(4,16),(4,17),(4,18),
        # English Lit
        (5,4),(5,5),(5,6),(5,12),(5,18),(5,19),(5,20)
    ]
    c.executemany("INSERT INTO course_students(course_id, student_id) VALUES (?,?)", mappings)
    conn.commit()
    conn.close()


def get_courses():
    conn = get_connection()
    rows = conn.execute("SELECT id, course_name FROM courses ORDER BY course_name").fetchall()
    conn.close()
    return rows


def get_students_for_course(course_id):
    conn = get_connection()
    rows = conn.execute("""
        SELECT s.id, s.student_name
        FROM students s
        JOIN course_students cs ON s.id = cs.student_id
        WHERE cs.course_id = ?
        ORDER BY s.student_name
    """, (course_id,)).fetchall()
    conn.close()
    return rows