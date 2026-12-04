
from flask import jsonify, request, session

# =====================================
# YOUTHBRIDGE AI CHATBOT
# =====================================

CATEGORIES = {
    "Tech": [
        "Front-End Developer",
        "Full-Stack Developer",
        "Python Developer",
        "UI/UX Designer",
        "Email Developer",
        "Data Analyst"
    ],

    "Science": [
        "Research Scientist",
        "Biotechnologist",
        "Environmental Scientist"
    ],

    "Medical": [
        "Doctor (MBBS)",
        "Nurse",
        "Pharmacist",
        "Physiotherapist"
    ],

    "Engineering": [
        "Mechanical Engineer",
        "Civil Engineer",
        "Electrical Engineer",
        "Electronics Engineer"
    ],

    "Business": [
        "Business Analyst",
        "Digital Marketing Specialist",
        "Financial Analyst",
        "Entrepreneur"
    ],

    "HR": [
        "HR Executive",
        "Talent Acquisition Specialist",
        "Learning and Development Specialist"
    ],

    "Law": [
        "Lawyer / Advocate",
        "Corporate Lawyer",
        "Company Secretary"
    ]
}

GREETINGS = {
    "", "hi", "hello", "hey", "start",
    "restart", "vanakkam"
}

NO_SKILLS = {
    "none", "no", "0", "illa",
    "illai", "theriyadhu"
}


def register_chatbot(app, career_data, learning_resources):

    # =====================================
    # RESPONSE FUNCTION
    # =====================================

    def reply(text, options=None, multi=False, links=None):

        return jsonify({
            "reply": text,
            "options": options or [],
            "multi": multi,
            "links": links or []
        })

    # =====================================
    # FIND CAREER
    # =====================================

    def find_career(name):

        for career in career_data:

            if career.lower() == name.strip().lower():
                return career

        return None

    # =====================================
    # GET CATEGORY SKILLS
    # =====================================

    def skills_for(category):

        seen = []

        for career in CATEGORIES[category]:

            for skill in career_data.get(
                career, {}
            ).get("skills", []):

                if skill not in seen:
                    seen.append(skill)

        return seen

    # =====================================
    # SMART CAREER QUESTION ANSWERS
    # =====================================

    def answer_general_question(message):

        q = message.lower().strip()

        # Identify a career mentioned in the question
        for career_name, info in career_data.items():

            if career_name.lower() in q:

                skills = info.get("skills", [])
                jobs = info.get("jobs", [])
                roadmap = info.get("roadmap", [])

                return (
                    f"{career_name} is a career option worth exploring.\n\n"
                    f"Required skills: {', '.join(skills[:8])}\n\n"
                    f"Possible job roles: {', '.join(jobs[:6])}\n\n"
                    f"Learning roadmap: "
                    f"{'; '.join(roadmap[:5])}\n\n"
                    "Build practical projects and improve your skills "
                    "to prepare for this career."
                )

        # MCA / fresher guidance
        if "mca" in q or "fresher" in q:

            return (
                "As an MCA fresher, you can explore several IT careers:\n\n"
                "1. Python Developer\n"
                "2. Front-End Developer\n"
                "3. Full-Stack Developer\n"
                "4. Data Analyst\n"
                "5. UI/UX Designer\n\n"
                "Start by choosing one field, learning its core skills, "
                "building 2 or 3 projects and preparing your resume."
            )

        # Job search
        if any(x in q for x in [
            "find a job", "looking for a job", "need a job",
            "job opportunities", "get a job", "jobs for"
        ]):

            return (
                "To prepare for a job, follow these steps:\n\n"
                "1. Choose your preferred career role.\n"
                "2. Learn the required technical skills.\n"
                "3. Build practical projects.\n"
                "4. Prepare a professional resume.\n"
                "5. Practice interviews.\n"
                "6. Apply through trusted job portals and company websites.\n\n"
                "Tell me your education and skills so I can suggest "
                "suitable job roles."
            )

        # Resume
        if any(x in q for x in ["resume", "cv"]):

            return (
                "For a fresher resume, include:\n\n"
                "1. Career objective\n"
                "2. Education\n"
                "3. Technical skills\n"
                "4. Academic projects\n"
                "5. Internship experience\n"
                "6. Certifications\n\n"
                "Highlight your real skills and projects. "
                "Avoid adding experience you do not have."
            )

        # Interview
        if "interview" in q:

            return (
                "Prepare for interviews in these areas:\n\n"
                "1. Self introduction\n"
                "2. Technical fundamentals\n"
                "3. Programming basics\n"
                "4. Project explanation\n"
                "5. Strengths and career goals\n\n"
                "Practice answering questions clearly and confidently."
            )

        # Salary
        if "salary" in q or "pay" in q:

            return (
                "Salary depends on the job role, company, location, "
                "skills and experience. Freshers should focus on "
                "building strong fundamentals, practical projects "
                "and communication skills. Which job role are you "
                "interested in?"
            )

        # Internship
        if "internship" in q:

            return (
                "Internships help you gain practical experience.\n\n"
                "Prepare a resume, build a portfolio, upload your "
                "projects to GitHub and apply for relevant internships. "
                "Check company details before sharing personal information."
            )

        # Coding
        if any(x in q for x in [
            "coding", "programming", "python", "javascript"
        ]):

            return (
                "Programming is useful for many technology careers.\n\n"
                "Start with programming fundamentals, conditions, "
                "loops, functions and data structures. Then build "
                "small projects and upload them to GitHub.\n\n"
                "Python, JavaScript and Java are useful languages "
                "depending on your target career."
            )

        # UI/UX
        if "ui/ux" in q or "ui ux" in q or "design" in q:

            return (
                "UI/UX Design focuses on creating useful and "
                "user-friendly digital experiences.\n\n"
                "Learn design principles, colour theory, typography, "
                "wireframing and prototyping. Practice with Figma "
                "and create a portfolio of sample designs."
            )

        # Data Analyst
        if "data analyst" in q or "data analysis" in q:

            return (
                "A Data Analyst collects, cleans and analyses data "
                "to find useful insights.\n\n"
                "Important skills include Excel, SQL, statistics, "
                "Python and Power BI. Practice with real datasets "
                "and create data visualisation projects."
            )

        # Web development
        if "web development" in q or "website" in q:

            return (
                "Web development involves creating websites and "
                "web applications.\n\n"
                "Start with HTML, CSS and JavaScript. Then learn "
                "a backend technology such as Python Flask and "
                "database concepts such as SQL. Build responsive projects."
            )

        # Career roadmap
        if "roadmap" in q or "how to become" in q:

            return (
                "I can help you prepare a career roadmap. "
                "First choose a target role, learn its required "
                "skills, practise with projects, build a portfolio "
                "and prepare for interviews. Which career role "
                "would you like to explore?"
            )

        return None

    # =====================================
    # START CHATBOT
    # =====================================

    def start():

        session["chat"] = {
            "stage": "category"
        }

        name = session.get(
            "student_username", "Friend"
        )

        return reply(
            f"Vanakkam {name}! Naan YouthBridge Career Bot. "
            "Edhu field la unaku interest irukku?",
            options=list(CATEGORIES)
        )

    # =====================================
    # RESULT OPTIONS
    # =====================================

    def result_options(top):

        return (
            [f"Roadmap: {career}" for career in top]
            + ["Try another field", "Bye"]
        )

    # =====================================
    # SHOW CAREER RESULTS
    # =====================================

    def show_results(state, category, user_skills):

        scored = []

        for career in CATEGORIES[category]:

            if career not in career_data:
                continue

            required = career_data[career].get(
                "skills", []
            )

            if not required:
                continue

            matched = [
                skill for skill in required
                if skill.lower() in user_skills
            ]

            missing = [
                skill for skill in required
                if skill.lower() not in user_skills
            ]

            ratio = len(matched) / len(required)

            scored.append(
                (career, matched, missing, ratio)
            )

        scored.sort(
            key=lambda item: item[3],
            reverse=True
        )

        top = scored[:3]

        # No career data available

        if not top:

            state["stage"] = "category"

            session["chat"] = state

            return reply(
                "Indha field-ku career details innum add pannala. "
                "Vera field select pannunga.",
                options=list(CATEGORIES)
            )

        # Result message

        if user_skills:

            lines = [
                "Unga skills ku best match aagura careers:"
            ]

        else:

            lines = [
                "Beginner ah irukkinga, paravala! "
                "Inga irundhu aarambikalam:"
            ]

        for i, (career, matched, missing, ratio) in enumerate(
            top, 1
        ):

            lines.append(
                f"\n{i}. {career} "
                f"({round(ratio * 100)}% match)\n"
                f"   Theriyum: {', '.join(matched) if matched else '-'}\n"
                f"   Kathukanum: {', '.join(missing) if missing else '-'}"
            )

        # Learning resources

        links = []

        for skill in top[0][2]:

            resource = learning_resources.get(
                skill.lower()
            )

            if resource is None:
                resource = learning_resources.get(skill)

            if resource:
                links.append(resource)

        if links:

            lines.append(
                f"\n{top[0][0]} ku free learning links keela irukku:"
            )

        state["stage"] = "results"

        state["top"] = [
            item[0] for item in top
        ]

        session["chat"] = state

        return reply(
            "\n".join(lines),
            options=result_options(state["top"]),
            links=links[:5]
        )

    # =====================================
    # SHOW CAREER ROADMAP
    # =====================================

    def show_roadmap(state, career):

        info = career_data[career]

        roadmap = info.get("roadmap", [])

        jobs = info.get("jobs", [])

        steps = "\n".join(
            f"{i}. {step}"
            for i, step in enumerate(roadmap, 1)
        )

        text = (
            f"{career} Roadmap:\n"
            f"{steps}\n\n"
            f"Jobs: {', '.join(jobs)}"
        )

        top = state.get("top") or [career]

        return reply(
            text,
            options=result_options(top)
        )

    # =====================================
    # CHAT ROUTE
    # =====================================

    @app.route("/chat", methods=["POST"])
    def chat():

        # Login verification

        if not session.get("student_logged_in"):

            return jsonify({
                "reply": "Please login first.",
                "options": [],
                "multi": False,
                "links": []
            }), 401

        data = request.get_json(
            silent=True
        ) or {}

        msg = str(
            data.get("message", "")
        ).strip()[:300]

        low = msg.lower()

        state = session.get("chat") or {}

        # Greeting

        if low in GREETINGS or not state:

            return start()

        # Exit chatbot

        if low in ("bye", "exit", "quit"):

            session.pop("chat", None)

            return reply(
                "All the best! Unga career journey success aagattum! "
                "Meendum pesa 'hi' nu type pannunga."
            )

        # Try another category

        if low == "try another field":

            return start()

        # Roadmap selection

        candidate = (
            msg.split(":", 1)[1]
            if low.startswith("roadmap:")
            else msg
        )

        career = find_career(candidate)

        if career:
            return show_roadmap(
                state, career
            )

        stage = state.get("stage")

        # Answer normal career questions
        general_answer = answer_general_question(msg)

        if general_answer:
            return reply(
                general_answer,
                options=list(CATEGORIES)
            )

        # =====================================
        # CATEGORY SELECTION + JOB QUESTIONS
        # =====================================

        if stage == "category":

            # JOB RELATED KEYWORDS
            job_keywords = [
                "job", "career", "work", "employment",
                "vacancy", "profession", "salary",
                "coding", "developer", "programmer",
                "resume", "cv", "interview",
                "qualification", "roadmap", "future",
                "scope", "fresher", "job opportunities"
            ]

            # GENERAL JOB QUESTIONS
            if any(word in low for word in job_keywords):

                if any(word in low for word in ["resume", "cv"]):
                    return reply(
                        "As a fresher, create a resume with your "
                        "education, technical skills, projects, "
                        "certifications and contact details. "
                        "Highlight your practical knowledge."
                    )

                elif "interview" in low:
                    return reply(
                        "Prepare your self-introduction, technical "
                        "skills, academic projects and communication. "
                        "Practice common interview questions."
                    )

                elif any(word in low for word in [
                    "coding", "programmer", "developer"
                ]):
                    return reply(
                        "You can explore Front-End Developer, "
                        "Full-Stack Developer and Python Developer "
                        "roles. Learn programming and build projects.",
                        options=["Tech"]
                    )

                elif any(word in low for word in [
                    "salary", "scope", "future"
                ]):
                    return reply(
                        "Career growth and salary depend on your "
                        "skills, experience and industry. Choose "
                        "a field based on your interests.",
                        options=list(CATEGORIES)
                    )

                elif any(word in low for word in [
                    "roadmap", "how to become"
                ]):
                    return reply(
                        "I can help you create a career roadmap. "
                        "Choose your interested field first.",
                        options=list(CATEGORIES)
                    )

                else:
                    return reply(
                        "I can guide you with job roles, career "
                        "options, required skills and learning paths. "
                        "Which field interests you?",
                        options=list(CATEGORIES)
                    )

            # CATEGORY MATCHING
            selected_category = None

            for category in CATEGORIES:
                if category.lower() == low.strip():
                    selected_category = category
                    break

            if not selected_category:
                for category in CATEGORIES:
                    if category.lower() in low.strip():
                        selected_category = category
                        break

            if selected_category:

                state = {
                    "stage": "skills",
                    "category": selected_category
                }

                session["chat"] = state

                available_skills = skills_for(selected_category)

                if not available_skills:
                    return reply(
                        "Indha field-ku skills details "
                        "innum add pannala. Vera field select pannunga.",
                        options=list(CATEGORIES)
                    )

                return reply(
                    f"Super, {selected_category} nalla choice! "
                    "Unaku theriyura skills select pannunga, "
                    "apram Done click pannunga. "
                    "Edhuvum theriyalana 'none' type pannunga.",
                    options=available_skills,
                    multi=True
                )

            return reply(
                "I can help with job and career guidance. "
                "You can ask about jobs, skills, salary, resume "
                "or select a career field below.",
                options=list(CATEGORIES)
            )

        # =====================================
        # SKILL SELECTION
        # =====================================

        if stage == "skills":
            if low in NO_SKILLS:
                user_skills = []
            else:
                user_skills = [
                    skill.strip().lower()
                    for skill in msg.split(",")
                    if skill.strip()
                ]

            return show_results(
                state,
                state["category"],
                user_skills
            )
        # =====================================
        # RESULT STAGE
        # =====================================

        if stage == "results":
            return reply(
                "Keela irukkura options la ondru select pannunga.",
                options=result_options(
                    state.get("top", [])
                )
            )

            return start()
