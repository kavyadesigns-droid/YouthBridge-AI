


from flask import Flask, render_template, request, redirect, session
import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash
from chatbot import register_chatbot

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

    # STUDENT LOGIN TABLE
    conn.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE,
            password_hash TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # OLD DATABASE MIGRATION
    columns = [
        row[1] for row in conn.execute(
            "PRAGMA table_info(users)"
        ).fetchall()
    ]

    if "password_hash" not in columns:
        conn.execute(
            "ALTER TABLE users ADD COLUMN password_hash TEXT"
        )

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
    # ---------------- TECH (existing) ----------------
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


    "Software Developer": {
        "skills": [
            "python",
            "java",
            "c programming",
            "html",
            "css",
            "javascript",
            "sql",
            "git",
            "data structures",
            "problem solving"
        ],

        "roadmap": [
            "Programming Fundamentals",
            "Python or Java Programming",
            "Data Structures and Algorithms",
            "Object-Oriented Programming",
            "Database Management and SQL",
            "Web Development Fundamentals",
            "Git and GitHub",
            "Build a Software Development Project"
        ],

        "jobs": [
            "Junior Software Developer",
            "Software Developer Intern",
            "Application Developer Trainee",
            "Python Developer",
            "Java Developer Trainee"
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
    },

    # ---------------- SCIENCE ----------------
    "Research Scientist": {
        "skills": ["research methodology", "data analysis", "scientific writing",
                   "laboratory techniques", "statistics", "critical thinking"],
        "roadmap": [
            "Strong Foundation in Physics, Chemistry or Biology",
            "Research Methodology",
            "Laboratory Techniques",
            "Statistics and Data Analysis",
            "Scientific Paper Writing",
            "Complete a Research Project or Internship"
        ],
        "jobs": [
            "Junior Research Fellow (JRF)",
            "Research Assistant",
            "Laboratory Technician"
        ]
    },

    "Biotechnologist": {
        "skills": ["molecular biology", "microbiology", "genetics",
                   "bioinformatics", "lab safety", "pcr"],
        "roadmap": [
            "Cell and Molecular Biology",
            "Genetics and Genomics",
            "Microbiology Lab Techniques",
            "Bioinformatics Basics",
            "Industrial Biotechnology",
            "Biotech Lab Internship"
        ],
        "jobs": [
            "Biotechnology Trainee",
            "Quality Control Analyst",
            "Research Associate (Biotech)"
        ]
    },

    "Environmental Scientist": {
        "skills": ["ecology", "environmental impact assessment", "gis",
                   "field sampling", "sustainability", "data analysis"],
        "roadmap": [
            "Environmental Science Fundamentals",
            "Ecology and Climate Studies",
            "GIS and Remote Sensing",
            "Environmental Impact Assessment (EIA)",
            "Environmental Laws and Policy",
            "Field Study or Internship"
        ],
        "jobs": [
            "Environmental Analyst",
            "Sustainability Intern",
            "GIS Technician"
        ]
    },

    # ---------------- MEDICAL ----------------
    "Doctor (MBBS)": {
        "skills": ["anatomy", "physiology", "clinical diagnosis",
                   "patient communication", "medical ethics", "emergency care"],
        "roadmap": [
            "Clear NEET-UG Entrance Exam",
            "Complete MBBS (4.5 Years)",
            "Compulsory Rotating Internship (1 Year)",
            "Clinical Practice and Case Studies",
            "Prepare for NEET-PG for Specialization",
            "MD/MS Specialization"
        ],
        "jobs": [
            "Medical Intern",
            "Junior Resident Doctor",
            "General Practitioner"
        ]
    },

    "Nurse": {
        "skills": ["patient care", "clinical procedures", "first aid",
                   "medication administration", "communication", "empathy"],
        "roadmap": [
            "B.Sc Nursing or GNM Course",
            "Clinical Training in Hospitals",
            "Registration with Nursing Council",
            "Specialize (ICU, Pediatric, Surgical)",
            "Advanced Certification or M.Sc Nursing"
        ],
        "jobs": [
            "Staff Nurse",
            "Nursing Trainee",
            "Community Health Nurse"
        ]
    },

    "Pharmacist": {
        "skills": ["pharmacology", "drug dispensing", "pharmaceutics",
                   "medicinal chemistry", "inventory management", "patient counselling"],
        "roadmap": [
            "D.Pharm or B.Pharm",
            "Pharmacology and Pharmaceutics",
            "Pharmacy Council Registration",
            "Hospital or Retail Pharmacy Internship",
            "M.Pharm or Pharm.D for Advanced Roles"
        ],
        "jobs": [
            "Pharmacist Trainee",
            "Hospital Pharmacist",
            "Quality Assurance Associate (Pharma)"
        ]
    },

    "Physiotherapist": {
        "skills": ["anatomy", "rehabilitation", "exercise therapy",
                   "manual therapy", "patient assessment", "electrotherapy"],
        "roadmap": [
            "Bachelor of Physiotherapy (BPT)",
            "Musculoskeletal and Neuro Rehabilitation",
            "Clinical Internship",
            "Sports or Pediatric Specialization",
            "MPT for Advanced Practice"
        ],
        "jobs": [
            "Physiotherapy Intern",
            "Junior Physiotherapist",
            "Rehabilitation Assistant"
        ]
    },

    # ---------------- ENGINEERING ----------------
    "Mechanical Engineer": {
        "skills": ["autocad", "solidworks", "thermodynamics",
                   "manufacturing processes", "fluid mechanics", "cad/cam"],
        "roadmap": [
            "Engineering Mechanics and Thermodynamics",
            "AutoCAD and SolidWorks",
            "Manufacturing Processes",
            "Machine Design",
            "CAD/CAM and Industry Software",
            "Internship in a Manufacturing Plant"
        ],
        "jobs": [
            "Graduate Engineer Trainee (Mechanical)",
            "Design Engineer Intern",
            "Production Engineer Trainee"
        ]
    },

    "Civil Engineer": {
        "skills": ["autocad", "structural analysis", "surveying",
                   "construction management", "staad pro", "estimation"],
        "roadmap": [
            "Structural Engineering Basics",
            "Surveying and Geotechnical Engineering",
            "AutoCAD and STAAD Pro",
            "Estimation and Costing",
            "Construction Project Management",
            "Site Internship"
        ],
        "jobs": [
            "Site Engineer Trainee",
            "Junior Civil Engineer",
            "Quantity Surveyor Intern"
        ]
    },

    "Electrical Engineer": {
        "skills": ["circuit analysis", "power systems", "matlab",
                   "plc", "electrical machines", "control systems"],
        "roadmap": [
            "Circuit Theory and Electrical Machines",
            "Power Systems",
            "Control Systems",
            "MATLAB and Simulation",
            "PLC and SCADA",
            "Industrial Training"
        ],
        "jobs": [
            "Graduate Engineer Trainee (Electrical)",
            "Electrical Design Intern",
            "Maintenance Engineer Trainee"
        ]
    },

    "Electronics Engineer": {
        "skills": ["embedded systems", "vlsi", "microcontrollers",
                   "pcb design", "c programming", "signal processing"],
        "roadmap": [
            "Analog and Digital Electronics",
            "C Programming for Embedded Systems",
            "Microcontrollers (Arduino, ARM)",
            "PCB Design",
            "VLSI or IoT Specialization",
            "Build an Embedded Project"
        ],
        "jobs": [
            "Embedded Systems Intern",
            "Hardware Engineer Trainee",
            "VLSI Design Trainee"
        ]
    },

    # ---------------- BUSINESS ----------------
    "Business Analyst": {
        "skills": ["excel", "sql", "requirement gathering",
                   "data visualization", "communication", "problem solving"],
        "roadmap": [
            "Business Fundamentals",
            "Excel and SQL",
            "Requirement Gathering and Documentation",
            "Data Visualization (Power BI or Tableau)",
            "Agile and Scrum Basics",
            "Case Study or Internship Project"
        ],
        "jobs": [
            "Junior Business Analyst",
            "Business Analyst Intern",
            "Operations Analyst Trainee"
        ]
    },

    "Digital Marketing Specialist": {
        "skills": ["seo", "social media marketing", "google ads",
                   "content marketing", "analytics", "email marketing"],
        "roadmap": [
            "Marketing Fundamentals",
            "SEO and Content Marketing",
            "Social Media Marketing",
            "Google Ads and Meta Ads",
            "Google Analytics",
            "Run a Live Campaign"
        ],
        "jobs": [
            "Digital Marketing Intern",
            "SEO Executive",
            "Social Media Executive"
        ]
    },

    "Financial Analyst": {
        "skills": ["financial modeling", "excel", "accounting",
                   "valuation", "risk analysis", "financial reporting"],
        "roadmap": [
            "Accounting and Finance Basics",
            "Advanced Excel",
            "Financial Statement Analysis",
            "Financial Modeling and Valuation",
            "CFA / CA / MBA Finance (Optional Paths)",
            "Finance Internship"
        ],
        "jobs": [
            "Junior Financial Analyst",
            "Finance Intern",
            "Investment Banking Analyst Trainee"
        ]
    },

    "Entrepreneur": {
        "skills": ["leadership", "business planning", "marketing",
                   "financial management", "networking", "risk taking"],
        "roadmap": [
            "Identify a Market Problem",
            "Business Plan and Model Canvas",
            "Basics of Finance and Legal Registration",
            "Build an MVP or Pilot",
            "Marketing and Customer Acquisition",
            "Apply to Incubators or Funding Programs"
        ],
        "jobs": [
            "Startup Intern",
            "Business Development Associate",
            "Founder / Co-Founder"
        ]
    },

    # ---------------- HR ----------------
    "HR Executive": {
        "skills": ["recruitment", "communication", "employee engagement",
                   "labour laws", "hris", "interviewing"],
        "roadmap": [
            "HR Fundamentals",
            "Recruitment and Talent Acquisition",
            "Labour Laws and Compliance",
            "Employee Engagement and Retention",
            "HRIS Tools (Zoho People, SAP HR)",
            "HR Internship"
        ],
        "jobs": [
            "HR Intern",
            "Recruitment Executive",
            "HR Generalist Trainee"
        ]
    },

    "Talent Acquisition Specialist": {
        "skills": ["sourcing", "linkedin recruiter", "interviewing",
                   "negotiation", "applicant tracking systems", "communication"],
        "roadmap": [
            "Recruitment Lifecycle",
            "Candidate Sourcing Techniques",
            "Interview and Assessment Methods",
            "Applicant Tracking Systems",
            "Salary Negotiation and Offer Management",
            "Recruitment Internship"
        ],
        "jobs": [
            "Recruitment Intern",
            "Talent Acquisition Executive",
            "Technical Recruiter Trainee"
        ]
    },

    "Learning and Development Specialist": {
        "skills": ["training design", "presentation", "needs analysis",
                   "e-learning tools", "coaching", "communication"],
        "roadmap": [
            "Adult Learning Principles",
            "Training Needs Analysis",
            "Instructional Design",
            "E-Learning Tools (Articulate, Canva)",
            "Training Delivery and Evaluation",
            "Conduct a Mock Training Program"
        ],
        "jobs": [
            "L&D Intern",
            "Training Coordinator",
            "Corporate Trainer Trainee"
        ]
    },
    
    # ================= CYBER FORENSICS =================

    "Cyber Forensics Analyst": {
        "skills": [
            "cybersecurity",
            "computer networks",
            "digital forensics",
            "network forensics",
            "disk forensics",
            "memory forensics",
            "evidence preservation",
            "incident response"
        ],

        "roadmap": [
            "Computer Fundamentals and Operating Systems",
            "Computer Networking Basics",
            "Cybersecurity Fundamentals",
            "Digital Forensics Fundamentals",
            "Disk and File System Forensics",
            "Memory and Network Forensics",
            "Digital Evidence Collection and Preservation",
            "Practical Digital Forensics Project"
        ],

        "jobs": [
            "Cyber Forensics Intern",
            "Digital Forensics Analyst",
            "Cybersecurity Analyst Trainee",
            "Computer Forensics Investigator",
            "Incident Response Analyst"
        ]
    },

    "Digital Forensics Investigator": {
        "skills": [
            "digital evidence collection",
            "computer forensics",
            "mobile forensics",
            "disk imaging",
            "log analysis",
            "chain of custody",
            "malware analysis",
            "report writing"
        ],

        "roadmap": [
            "Digital Investigation Fundamentals",
            "Computer and Mobile Forensics",
            "Disk Imaging and Data Recovery",
            "Log and File System Analysis",
            "Memory Forensics",
            "Evidence Handling and Chain of Custody",
            "Forensic Tools (Autopsy, FTK Imager)",
            "Digital Investigation Case Study"
        ],

        "jobs": [
            "Digital Forensics Intern",
            "Forensic Investigation Assistant",
            "Mobile Forensics Analyst",
            "Digital Evidence Analyst",
            "Forensics Lab Assistant"
        ]
    },

    "Incident Response Analyst": {
        "skills": [
            "cybersecurity",
            "network security",
            "log analysis",
            "malware analysis",
            "incident response",
            "threat detection",
            "computer networks",
            "python"
        ],

        "roadmap": [
            "Cybersecurity Fundamentals",
            "Network Security",
            "Security Monitoring and Log Analysis",
            "Malware Analysis Basics",
            "Incident Detection and Response",
            "Digital Evidence Preservation",
            "SIEM Tools Fundamentals",
            "Incident Response Practical Project"
        ],

        "jobs": [
            "SOC Analyst Trainee",
            "Incident Response Intern",
            "Security Operations Analyst",
            "Cybersecurity Analyst",
            "Junior Incident Response Analyst"
        ]
    },

    # ---------------- LAW ----------------
    "Lawyer / Advocate": {
        "skills": ["legal research", "legal drafting", "argumentation",
                   "constitutional law", "critical thinking", "public speaking"],
        "roadmap": [
            "Clear CLAT or Other Law Entrance Exams",
            "Complete LLB / BA LLB (3 or 5 Years)",
            "Moot Courts and Legal Research",
            "Internships with Lawyers and Courts",
            "Enroll with the State Bar Council",
            "Clear AIBE (All India Bar Examination)"
        ],
        "jobs": [
            "Junior Advocate",
            "Law Intern",
            "Legal Research Assistant"
        ]
    },

    "Corporate Lawyer": {
        "skills": ["contract drafting", "company law", "negotiation",
                   "due diligence", "intellectual property", "compliance"],
        "roadmap": [
            "LLB with Corporate Law Focus",
            "Contract Drafting and Negotiation",
            "Company Law and SEBI Regulations",
            "Intellectual Property Law",
            "Internship at a Law Firm or Corporate Legal Team",
            "LLM in Corporate Law (Optional)"
        ],
        "jobs": [
            "Associate (Law Firm)",
            "Legal Executive",
            "Compliance Analyst"
        ]
    },

    "Company Secretary": {
        "skills": ["corporate governance", "company law", "compliance",
                   "financial regulations", "drafting", "board meetings"],
        "roadmap": [
            "CS Foundation (ICSI)",
            "CS Executive",
            "CS Professional",
            "Practical Training (15 to 24 Months)",
            "Become a Member of ICSI"
        ],
        "jobs": [
            "CS Trainee",
            "Compliance Executive",
            "Company Secretary (Junior)"
        ]
    }
}

# =====================================
# LEARNING RESOURCE LINKS
# =====================================


learning_resources = {
    # ================= WEB DEVELOPMENT =================
    "html": {"name": "HTML Tutorial", "url": "https://www.w3schools.com/html/"},
    "css": {"name": "CSS Tutorial", "url": "https://www.w3schools.com/css/"},
    "javascript": {"name": "JavaScript Tutorial", "url": "https://www.w3schools.com/js/"},
    "javascript advanced concepts": {"name": "Advanced JavaScript", "url": "https://javascript.info/"},
    "responsive design": {"name": "Responsive Web Design", "url": "https://www.w3schools.com/css/css_rwd_intro.asp"},
    "python": {"name": "Python Tutorial", "url": "https://www.w3schools.com/python/"},
    "sql": {"name": "SQL Tutorial", "url": "https://www.w3schools.com/sql/"},
    "git": {"name": "Git and GitHub Tutorial", "url": "https://www.w3schools.com/git/"},
    "react": {"name": "React Tutorial", "url": "https://www.w3schools.com/react/"},
    "flask": {"name": "Flask Documentation", "url": "https://flask.palletsprojects.com/"},
    "django": {"name": "Django Tutorial", "url": "https://docs.djangoproject.com/en/stable/intro/"},
    "rest apis": {"name": "REST API Learning", "url": "https://www.w3schools.com/js/js_api_intro.asp"},
    "object-oriented programming": {"name": "OOP in Python", "url": "https://www.w3schools.com/python/python_classes.asp"},
    "file handling": {"name": "Python File Handling", "url": "https://www.w3schools.com/python/python_file_handling.asp"},

    # ================= UI/UX DESIGN =================
    "figma": {"name": "Figma Learning", "url": "https://help.figma.com/"},
    "wireframing": {"name": "Wireframing Resources", "url": "https://www.figma.com/resource-library/"},
    "prototyping": {"name": "Figma Prototyping", "url": "https://help.figma.com/hc/en-us/categories/360002051613"},
    "color theory": {"name": "Color Theory", "url": "https://www.canva.com/colors/"},
    "user experience design": {"name": "UX Design Resources", "url": "https://www.nngroup.com/articles/definition-user-experience/"},

    # ================= EMAIL DEVELOPMENT =================
    "mailchimp": {"name": "Mailchimp Resources", "url": "https://mailchimp.com/resources/"},
    "html email development": {"name": "HTML Email Development", "url": "https://www.w3schools.com/html/"},
    "inline css": {"name": "Inline CSS Tutorial", "url": "https://www.w3schools.com/css/"},
    "table-based layouts": {"name": "HTML Tables", "url": "https://www.w3schools.com/html/html_tables.asp"},
    "email marketing tools": {"name": "Email Marketing Learning", "url": "https://academy.hubspot.com/"},

    # ================= DATA ANALYTICS =================
    "excel": {"name": "Excel Tutorial", "url": "https://www.w3schools.com/excel/"},
    "statistics": {"name": "Statistics Tutorial", "url": "https://www.w3schools.com/statistics/"},
    "power bi": {"name": "Power BI Learning", "url": "https://learn.microsoft.com/en-us/training/powerplatform/power-bi/"},
    "python for data analysis": {"name": "Kaggle Data Analysis", "url": "https://www.kaggle.com/learn"},
    "data analysis project": {"name": "Data Analysis Datasets", "url": "https://www.kaggle.com/datasets"},
    "data visualization": {"name": "Data Visualization", "url": "https://learn.microsoft.com/en-us/training/powerplatform/power-bi/"},

    # ================= SCIENCE =================
    "research methodology": {"name": "Research Methodology", "url": "https://swayam.gov.in/"},
    "laboratory techniques": {"name": "Science Learning", "url": "https://openstax.org/subjects/science"},
    "molecular biology": {"name": "Molecular Biology", "url": "https://openstax.org/subjects/science"},
    "microbiology": {"name": "Microbiology", "url": "https://openstax.org/subjects/science"},
    "genetics": {"name": "Genetics and Biology", "url": "https://www.khanacademy.org/science/biology"},
    "genetics and genomics": {"name": "Genetics and Genomics", "url": "https://www.khanacademy.org/science/biology"},
    "bioinformatics basics": {"name": "Bioinformatics Resources", "url": "https://www.ncbi.nlm.nih.gov/"},
    "environmental science fundamentals": {"name": "Environmental Science", "url": "https://openstax.org/subjects/science"},
    "ecology and climate studies": {"name": "Ecology and Climate", "url": "https://www.khanacademy.org/science/biology"},
    "gis and remote sensing": {"name": "GIS Training", "url": "https://www.qgis.org/en/site/forusers/trainingmaterial/"},

    # ================= MEDICAL =================
    "anatomy": {"name": "Anatomy and Physiology", "url": "https://openstax.org/details/books/anatomy-and-physiology-2e"},
    "physiology": {"name": "Physiology Learning", "url": "https://openstax.org/details/books/anatomy-and-physiology-2e"},
    "medical ethics": {"name": "Medical Ethics Courses", "url": "https://swayam.gov.in/"},
    "patient care": {"name": "Patient Care Learning", "url": "https://swayam.gov.in/"},
    "pharmacology": {"name": "Pharmacology Courses", "url": "https://swayam.gov.in/"},

    # ================= ENGINEERING =================
    "autocad": {"name": "AutoCAD Learning", "url": "https://www.autodesk.com/learn"},
    "solidworks": {"name": "SolidWorks Training", "url": "https://my.solidworks.com/training"},
    "thermodynamics": {"name": "Thermodynamics - NPTEL", "url": "https://nptel.ac.in/"},
    "manufacturing processes": {"name": "Manufacturing - NPTEL", "url": "https://nptel.ac.in/"},
    "structural engineering basics": {"name": "Structural Engineering", "url": "https://nptel.ac.in/"},
    "circuit analysis": {"name": "Circuit Analysis - NPTEL", "url": "https://nptel.ac.in/"},
    "embedded systems": {"name": "Arduino Learning", "url": "https://docs.arduino.cc/"},
    "pcb design": {"name": "PCB Design - KiCad", "url": "https://docs.kicad.org/"},
    "c programming": {"name": "C Programming", "url": "https://www.w3schools.com/c/"},
    "matlab": {"name": "MATLAB Tutorials", "url": "https://www.mathworks.com/learn/tutorials.html"},

    # ================= BUSINESS =================
    "business fundamentals": {"name": "Business Fundamentals", "url": "https://swayam.gov.in/"},
    "requirement gathering": {"name": "Business Analysis Resources", "url": "https://www.iiba.org/"},
    "seo": {"name": "Google Skillshop", "url": "https://skillshop.withgoogle.com/"},
    "social media marketing": {"name": "Meta Business Learning", "url": "https://www.facebook.com/business/learn"},
    "google ads": {"name": "Google Ads Training", "url": "https://skillshop.withgoogle.com/"},
    "content marketing": {"name": "Content Marketing", "url": "https://academy.hubspot.com/"},
    "accounting and finance basics": {"name": "Finance Basics", "url": "https://www.khanacademy.org/economics-finance-domain"},
    "advanced excel": {"name": "Advanced Excel", "url": "https://support.microsoft.com/en-us/excel"},
    "financial modeling": {"name": "Financial Modeling", "url": "https://swayam.gov.in/"},

    # ================= HR =================
    "hr fundamentals": {"name": "HR Fundamentals", "url": "https://swayam.gov.in/"},
    "recruitment lifecycle": {"name": "Recruitment Learning", "url": "https://www.coursera.org/search?query=recruitment"},
    "labour laws": {"name": "Labour Laws - India", "url": "https://labour.gov.in/"},
    "employee engagement": {"name": "Employee Engagement", "url": "https://www.shrm.org/"},
    "instructional design": {"name": "Instructional Design", "url": "https://www.open.edu/openlearn/"},

    # ================= LAW =================
    "legal research": {"name": "Legal Research", "url": "https://swayam.gov.in/"},
    "constitutional law": {"name": "Constitution of India", "url": "https://www.constitutionofindia.net/"},
    "company law": {"name": "Company Law - MCA", "url": "https://www.mca.gov.in/"},
    "corporate governance": {"name": "Corporate Governance - ICSI", "url": "https://www.icsi.edu/"},


    
    # ================= SOFTWARE DEVELOPER =================

    "programming fundamentals": {
        "name": "Harvard CS50",
        "url": "https://cs50.harvard.edu/x/"
    },
    "java": {
        "name": "Java Programming",
        "url": "https://www.w3schools.com/java/"
    },
    "c programming": {
        "name": "C Programming",
        "url": "https://www.w3schools.com/c/"
    },
    "data structures": {
        "name": "Data Structures and Algorithms",
        "url": "https://www.geeksforgeeks.org/data-structures/"
    },
    "algorithms": {
        "name": "Algorithm Learning",
        "url": "https://www.freecodecamp.org/learn/"
    },
    "object-oriented programming": {
        "name": "OOP Concepts",
        "url": "https://www.w3schools.com/java/java_oop.asp"
    },
    "database management": {
        "name": "Database Management",
        "url": "https://www.w3schools.com/sql/"
    },
    "software development": {
        "name": "Software Development",
        "url": "https://www.freecodecamp.org/learn/"
    },
    "problem solving": {
        "name": "Coding Problem Solving",
        "url": "https://www.hackerrank.com/domains/algorithms"
    },
    "git and github": {
        "name": "GitHub Skills",
        "url": "https://skills.github.com/"
    },
    "software development project": {
        "name": "Project-Based Learning",
        "url": "https://www.freecodecamp.org/learn/"
    },


    # ================= CYBER FORENSICS =================
    "mailchimp": {
    "name": "Mailchimp Resources",
    "url": "https://mailchimp.com/resources/"
    },
    "cybersecurity": {
        "name": "Cybersecurity Fundamentals",
        "url": "https://skillsforall.com/"
    },
    "computer networks": {
        "name": "Computer Networking",
        "url": "https://www.geeksforgeeks.org/computer-network-tutorials/"
    },
    "digital forensics": {
        "name": "Digital Forensics Fundamentals",
        "url": "https://app.esecurityinstitute.com/courses/digital-forensics-fundamentals"
    },
    "computer forensics": {
        "name": "Computer Forensics",
        "url": "https://app.esecurityinstitute.com/courses/digital-forensics-fundamentals"
    },
    "network forensics": {
        "name": "Network Forensics - Wireshark",
        "url": "https://www.wireshark.org/docs/"
    },
    "disk forensics": {
        "name": "Disk Forensics - Autopsy",
        "url": "https://www.autopsy.com/support/training/"
    },
    "memory forensics": {
        "name": "Memory Forensics - Volatility",
        "url": "https://volatility3.readthedocs.io/"
    },
    "evidence preservation": {
        "name": "Digital Evidence Preservation",
        "url": "https://www.swgde.org/"
    },
    "digital evidence collection": {
        "name": "Digital Evidence Collection",
        "url": "https://csrc.nist.gov/pubs/sp/800/86/final"
    },
    "mobile forensics": {
        "name": "Mobile Forensics",
        "url": "https://app.esecurityinstitute.com/courses/digital-forensics-fundamentals"
    },
    "disk imaging": {
        "name": "Disk Imaging and Forensics",
        "url": "https://www.autopsy.com/"
    },
    "log analysis": {
        "name": "Log Analysis",
        "url": "https://www.splunk.com/en_us/training.html"
    },
    "incident response": {
        "name": "Incident Response - CISA",
        "url": "https://www.cisa.gov/resources-tools"
    },
    "malware analysis": {
        "name": "Malware Analysis",
        "url": "https://malwareunicorn.org/"
    },
    "threat detection": {
        "name": "Threat Detection",
        "url": "https://skillsforall.com/"
    },
    "network security": {
        "name": "Network Security",
        "url": "https://skillsforall.com/"
    },
    "chain of custody": {
        "name": "Evidence Chain of Custody",
        "url": "https://www.swgde.org/"
    },
    "report writing": {
        "name": "Digital Forensics Report Resources",
        "url": "https://www.nist.gov/itl/ai/digital-forensics"
    },
    "autopsy": {
        "name": "Autopsy Forensics Tool",
        "url": "https://www.autopsy.com/"
    },
    "wireshark": {
        "name": "Wireshark Tutorial",
        "url": "https://www.wireshark.org/docs/"
    },
    "volatility": {
        "name": "Volatility Framework",
        "url": "https://volatility3.readthedocs.io/"
    },
    "python security": {
        "name": "Python Security",
        "url": "https://docs.python.org/3/library/security_warnings.html"
    },
    "siem tools fundamentals": {
        "name": "SIEM Fundamentals",
        "url": "https://www.splunk.com/en_us/training.html"
    }
}


# CHATBOT REGISTRATION
register_chatbot(app, career_data, learning_resources)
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
# RUN FLASK APPLICATION
# =====================================

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)