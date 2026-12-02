


from flask import Flask, render_template, request, redirect, session
import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash
app = Flask(__name__)
app.secret_key = "youthbridge_secret_key_2026"
# =====================================
# DATABASE CREATION
# =====================================


def create_database():
    conn = sqlite3.connect("youthbridge.db")

    # STUDENT DETAILS TABLE
    conn.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_name TEXT,
            education TEXT,
            skills TEXT,
            interest TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    columns = [
        row[1] for row in conn.execute(
            "PRAGMA table_info(users)"
        ).fetchall()
    ]

    if "password_hash" not in columns:
        conn.execute(
            "ALTER TABLE users ADD COLUMN password_hash TEXT"
        )
    # STUDENT LOGIN TABLE
    conn.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE,
            password TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()

create_database()

@app.route("/register", methods=["GET", "POST"])
def register():
    if session.get("student_logged_in"):
        return redirect("/")
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        password_hash = generate_password_hash(password)

        try:
            conn = sqlite3.connect("youthbridge.db")
            conn.execute(
                "INSERT INTO users (username, password_hash) VALUES (?, ?)",
                (username, password_hash)
            )
            conn.commit()
            conn.close()

            return redirect("/login")

        except sqlite3.IntegrityError:
            return render_template(
                "register.html",
                error="Username already exists!"
            )

    return render_template("register.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if session.get("student_logged_in"):
        return redirect("/")
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        conn = sqlite3.connect("youthbridge.db")
        user = conn.execute(
            "SELECT username, password_hash FROM users WHERE username = ?",
            (username,)
        ).fetchone()
        conn.close()

        if user and user[1] and check_password_hash(user[1], password):
            session["student_logged_in"] = True
            session["student_username"] = username
            return redirect("/")

        else:
            return render_template(
                "login.html",
                error="Invalid username or password!"
            )

    return render_template("login.html")

    @app.route("/student_logout")
    def student_logout():

        session.pop("student_logged_in", None)
        session.pop("student_username", None)

        return redirect("/login")
# =====================================
# YOUTHBRIDGE AI - CAREER DATABASE
# =====================================

career_data = {
    "Front-End Developer": {
        "skills": ["html", "css", "javascript", "git", "responsive design", "react"],
        "roadmap": [
            "JavaScript Advanced Concepts",
            "Responsive Web Design",
            "Git and GitHub",
            "React.js",
            "Build a Portfolio Website"
        ],
        "jobs": [
            "Junior Front-End Developer",
            "Web Design Intern",
            "React Developer Trainee"
        ]
    },

    "Full-Stack Developer": {
        "skills": ["html", "css", "javascript", "python", "sql", "git"],
        "roadmap": [
            "JavaScript",
            "Python Programming",
            "Flask or Django",
            "SQL Database",
            "REST APIs",
            "Build a Full-Stack Project"
        ],
        "jobs": [
            "Junior Full-Stack Developer",
            "Python Developer Intern",
            "Web Development Intern"
        ]
    },

    "Python Developer": {
        "skills": ["python", "sql", "git", "api", "django"],
        "roadmap": [
            "Python Fundamentals",
            "Object-Oriented Programming",
            "File Handling",
            "SQL Database",
            "Flask or Django",
            "Python Automation Project"
        ],
        "jobs": [
            "Junior Python Developer",
            "Python Developer Intern",
            "Python Automation Intern"
        ]
    },

    "UI/UX Designer": {
        "skills": ["figma", "html", "css", "wireframing", "prototyping"],
        "roadmap": [
            "Figma",
            "Wireframing",
            "Prototyping",
            "Color Theory",
            "User Experience Design",
            "Create a UI/UX Portfolio"
        ],
        "jobs": [
            "UI/UX Design Intern",
            "Junior UI Designer",
            "Figma Design Intern"
        ]
    },

    "Email Developer": {
        "skills": ["html", "css", "javascript", "mailchimp"],
        "roadmap": [
            "HTML Email Development",
            "Inline CSS",
            "Table-Based Layouts",
            "Email Marketing Tools",
            "Create a Promotional Newsletter"
        ],
        "jobs": [
            "Email Developer Intern",
            "HTML Email Developer",
            "Marketing Technology Intern"
        ]
    },

    "Data Analyst": {
        "skills": ["python", "sql", "excel", "statistics", "power bi"],
        "roadmap": [
            "Excel",
            "Python for Data Analysis",
            "Statistics",
            "SQL",
            "Power BI",
            "Data Analysis Project"
        ],
        "jobs": [
            "Junior Data Analyst",
            "Data Analyst Intern",
            "Business Intelligence Trainee"
        ]
    }
}

# =====================================
# LEARNING RESOURCE LINKS
# =====================================

learning_resources = {
    "html": {
        "name": "HTML Tutorial",
        "url": "https://www.w3schools.com/html/"
    },
    "css": {
        "name": "CSS Tutorial",
        "url": "https://www.w3schools.com/css/"
    },
    "javascript": {
        "name": "JavaScript Tutorial",
        "url": "https://www.w3schools.com/js/"
    },
    "python": {
        "name": "Python Tutorial",
        "url": "https://www.w3schools.com/python/"
    },
    "sql": {
        "name": "SQL Tutorial",
        "url": "https://www.w3schools.com/sql/"
    },
    "git": {
        "name": "Git Tutorial",
        "url": "https://www.w3schools.com/git/"
    },
    "react": {
        "name": "React Tutorial",
        "url": "https://www.w3schools.com/react/"
    },
    "excel": {
        "name": "Excel Tutorial",
        "url": "https://www.w3schools.com/excel/"
    },
    "statistics": {
        "name": "Statistics Tutorial",
        "url": "https://www.w3schools.com/statistics/"
    },
    "power bi": {
        "name": "Power BI Learning",
        "url": "https://learn.microsoft.com/en-us/training/powerplatform/power-bi/"
    },
    "figma": {
        "name": "Figma Learning",
        "url": "https://help.figma.com/"
    },
    "mailchimp": {
        "name": "Mailchimp Resources",
        "url": "https://mailchimp.com/resources/"
    }
}


# =====================================
# HOME PAGE
# =====================================

@app.route("/")
def home():

    if not session.get("student_logged_in"):
        return redirect("/login")

    return render_template("index.html")
# =====================================
# MODULE 1 & 2: SKILL ANALYSIS
# AND CAREER RECOMMENDATION
# =====================================

@app.route("/analyze", methods=["POST"])
def analyze():

    student_name = request.form.get("student_name", "").strip()
    education = request.form.get("education", "").strip()
    skills_input = request.form.get("skills", "").strip()
    interest = request.form.get("interest", "").strip()

    if not student_name or not education or not skills_input:
        return "Please enter your name, education and skills."

    student_skills = list(dict.fromkeys(
    skill.strip().lower()
    for skill in skills_input.split(",")
    if skill.strip()
))
            # SAVE STUDENT DETAILS

    try:
        with sqlite3.connect("youthbridge.db") as conn:

            conn.execute("""
                INSERT INTO students
                (student_name, education, skills, interest)
                VALUES (?, ?, ?, ?)
            """, (
                student_name,
                education,
                ", ".join(student_skills),
                interest
            ))

        print("Student details saved successfully!")

    except sqlite3.Error as e:
        print("Database Error:", e)

    recommendations = []
    for career, details in career_data.items():

        required = details["skills"]

        matched = [
            skill for skill in required
            if skill in student_skills
        ]

        missing = [
            skill for skill in required
            if skill not in student_skills
        ]

        score = (len(matched) / len(required)) * 100

        recommendations.append({
            "career": career,
            "score": round(score, 2),
            "matched": matched,
            "missing": missing
        })

    recommendations.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    top_careers = recommendations[:3]

    return render_template(
        "recommendations.html",
        student_name=student_name,
        education=education,
        student_skills=student_skills,
        interest=interest,
        recommendations=top_careers
    )


# =====================================
# MODULE 3 TO 8:
# CAREER SELECTION, ROADMAP,
# OPPORTUNITIES, PROGRESS & REPORT
# =====================================

@app.route("/report", methods=["POST"])
def report():

    student_name = request.form.get("student_name", "").strip()
    education = request.form.get("education", "").strip()

    student_name = request.form.get("student_name", "").strip()
    education = request.form.get("education", "").strip()

    student_skills = [
        skill.strip().lower()
        for skill in request.form.get("student_skills", "").split(",")
        if skill.strip()
    ]

    selected_career = request.form.get("career", "").strip()

    if selected_career not in career_data:
        return "Invalid career selection."

    details = career_data[selected_career]

    required = details["skills"]

    matched = [
        skill for skill in required
        if skill in student_skills
    ]

    missing = [
        skill for skill in required
        if skill not in student_skills
    ]

    score = round((len(matched) / len(required)) * 100, 2)

    roadmap = details["roadmap"]
    jobs = details["jobs"]

    resources = []

    for skill in required:
        if skill in learning_resources:
            resources.append(learning_resources[skill])

    completed_skills = list(set(request.form.getlist("completed")))

    completed_skills = [
        item for item in completed_skills
        if item in roadmap
    ]

    total = len(roadmap)
    completed = len(completed_skills)
    remaining = total - completed

    progress = round((completed / total) * 100, 2) if total > 0 else 0
    readiness_score = round((score + progress) / 2, 2)
    return render_template(
        "report.html",
        student_name=student_name,
        education=education,
        student_skills=student_skills,
        selected_career=selected_career,
        matched=matched,
        missing=missing,
        score=score,
        roadmap=roadmap,
        jobs=jobs,
        resources=resources,
        completed_skills=completed_skills,
        total=total,
        completed=completed,
        remaining=remaining,
        progress=progress,
        readiness_score=readiness_score
    )

# =====================================
# CAREER READINESS DASHBOARD
# =====================================

@app.route("/readiness", methods=["POST"])
def readiness():

    return render_template(
        "readiness.html",
        student_name=request.form.get("student_name"),
        education=request.form.get("education"),
        selected_career=request.form.get("career"),
        readiness_score=request.form.get("readiness_score"),
        score=request.form.get("score"),
        progress=request.form.get("progress"),
        matched=request.form.get("matched"),
        missing=request.form.get("missing")
    )

# =====================================
# ADMIN LOGIN
# =====================================

@app.route("/admin_login", methods=["GET", "POST"])
def admin_login():

    if request.method == "POST":

        username = request.form.get("username")
        password = request.form.get("password")

        if username == "admin" and password == "admin123":

            session["admin_logged_in"] = True

            return redirect("/admin")

        else:
            return render_template(
                "admin_login.html",
                error="Invalid username or password!"
            )

    return render_template("admin_login.html")
# =====================================
# ADMIN DASHBOARD
# =====================================


# =====================================
# ADMIN DASHBOARD
# =====================================

@app.route("/admin")
def admin():

    # CHECK ADMIN LOGIN
    if not session.get("admin_logged_in"):
        return redirect("/admin_login")

    conn = sqlite3.connect("youthbridge.db")
    conn.row_factory = sqlite3.Row

    students = conn.execute(
        "SELECT * FROM students ORDER BY id DESC"
    ).fetchall()

    conn.close()

    return render_template(
        "admin.html",
        students=students
    )


# =====================================
# DELETE STUDENT RECORD
# =====================================

@app.route("/delete_student/<int:student_id>", methods=["POST"])
def delete_student(student_id):

    # CHECK ADMIN LOGIN
    if not session.get("admin_logged_in"):
        return redirect("/admin_login")

    conn = sqlite3.connect("youthbridge.db")

    conn.execute(
        "DELETE FROM students WHERE id = ?",
        (student_id,)
    )

    conn.commit()
    conn.close()

    return redirect("/admin")
    # =====================================
# ADMIN LOGOUT
# =====================================

@app.route("/student_logout")
def student_logout():
    session.pop("student_logged_in", None)
    session.pop("student_username", None)

    return redirect("/login")
# =====================================
# RUN FLASK APPLICATION
# =====================================

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)