from flask import Flask, render_template, request, session
import os

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY") or "local-development-only"

# Career information database
def make_career(courses, skills, roles, internships, jobs):
    return {
        "courses": courses,
        "skills": skills,
        "roles": roles,
        "internships": internships,
        "jobs": jobs
    }


CAREER_DATA = {

    "Digital Marketing": make_career(
        ["Digital Marketing Fundamentals", "SEO and Google Analytics",
         "Social Media Marketing", "Content Marketing"],
        ["SEO", "Social Media Management", "Content Creation",
         "Communication", "Google Analytics"],
        ["Digital Marketing Executive", "SEO Executive",
         "Social Media Manager", "Content Marketing Executive"],
        ["Digital Marketing Intern", "SEO Intern",
         "Social Media Marketing Intern"],
        ["Digital Marketing Executive", "SEO Specialist",
         "Social Media Executive", "Content Strategist"]
    ),

    "Business Management": make_career(
        ["Business Management", "Entrepreneurship Development",
         "Project Management", "Business Communication"],
        ["Leadership", "Team Management", "Planning",
         "Communication", "Decision Making"],
        ["Business Development Executive", "Management Trainee",
         "Operations Executive", "Project Coordinator"],
        ["Business Development Intern", "Management Intern",
         "Operations Intern"],
        ["Business Development Executive", "Operations Coordinator",
         "Management Trainee"]
    ),

    "Finance and Accounting": make_career(
        ["Advanced Excel", "Financial Accounting", "Tally Prime",
         "GST and Taxation", "Financial Analysis"],
        ["Accounting", "Excel", "Tally", "Financial Analysis",
         "Attention to Detail"],
        ["Accountant", "Accounts Assistant", "Tax Assistant",
         "Financial Analyst"],
        ["Finance Intern", "Accounting Intern", "Taxation Intern"],
        ["Junior Accountant", "Accounts Executive",
         "Finance Assistant", "Tax Associate"]
    ),

    "Technology": make_career(
        ["Python Programming", "Web Development",
         "Data Analytics", "Computer Fundamentals"],
        ["Python", "Problem Solving", "Computer Skills",
         "Data Analysis", "Logical Thinking"],
        ["Python Developer", "Data Analyst", "Web Developer",
         "Technical Support Executive"],
        ["Python Development Intern", "Data Analyst Intern",
         "Web Development Intern"],
        ["Junior Python Developer", "Data Analyst",
         "Web Developer", "IT Support Executive"]
    ),

    "Design and Creativity": make_career(
        ["Graphic Design", "Canva Design", "UI/UX Design",
         "Adobe Photoshop"],
        ["Creativity", "Graphic Design", "Visual Communication",
         "Canva", "Design Thinking"],
        ["Graphic Designer", "UI/UX Designer",
         "Creative Designer", "Visual Content Creator"],
        ["Graphic Design Intern", "UI/UX Design Intern",
         "Creative Design Intern"],
        ["Junior Graphic Designer", "Creative Executive",
         "Visual Designer", "UI/UX Design Assistant"]
    ),

    "Biotechnology": make_career(
        ["Introduction to Biotechnology", "Molecular Biology",
         "Genetic Engineering", "Bioinformatics"],
        ["Laboratory Skills", "Research", "Biology",
         "Data Analysis", "Scientific Writing"],
        ["Biotechnologist", "Research Assistant",
         "Laboratory Assistant", "Bioinformatics Assistant"],
        ["Biotechnology Intern", "Research Intern",
         "Laboratory Intern"],
        ["Research Assistant", "Laboratory Technician",
         "Biotechnology Associate"]
    ),

    "Microbiology": make_career(
        ["General Microbiology", "Medical Microbiology",
         "Industrial Microbiology", "Food Microbiology"],
        ["Microscopy", "Laboratory Techniques", "Research",
         "Scientific Observation"],
        ["Microbiologist", "Laboratory Analyst",
         "Quality Control Assistant"],
        ["Microbiology Intern", "Lab Research Intern"],
        ["Junior Microbiologist", "Lab Analyst",
         "Quality Control Assistant"]
    ),

    "Biochemistry": make_career(
        ["Biochemistry Fundamentals", "Molecular Biology",
         "Clinical Biochemistry", "Enzymology"],
        ["Laboratory Skills", "Chemical Analysis",
         "Research", "Scientific Reporting"],
        ["Biochemistry Research Assistant",
         "Laboratory Analyst", "Clinical Lab Assistant"],
        ["Biochemistry Intern", "Research Intern"],
        ["Laboratory Assistant", "Research Associate",
         "Quality Control Analyst"]
    ),

    "Forensic Science": make_career(
        ["Introduction to Forensic Science",
         "Forensic Biology", "Forensic Chemistry",
         "Crime Scene Investigation"],
        ["Observation", "Scientific Analysis",
         "Attention to Detail", "Research"],
        ["Forensic Science Assistant",
         "Forensic Laboratory Assistant",
         "Crime Scene Investigation Assistant"],
        ["Forensic Science Intern",
         "Forensic Laboratory Intern"],
        ["Forensic Lab Assistant",
         "Scientific Assistant"]
    ),

    "Environmental Science": make_career(
        ["Environmental Studies", "Ecology",
         "Environmental Management", "Climate Science"],
        ["Research", "Environmental Awareness",
         "Data Collection", "Report Writing"],
        ["Environmental Research Assistant",
         "Environmental Consultant Assistant",
         "Conservation Assistant"],
        ["Environmental Science Intern",
         "Research Intern"],
        ["Environmental Field Assistant",
         "Research Assistant"]
    ),

    "Physics and Chemistry": make_career(
        ["Applied Physics", "General Chemistry",
         "Analytical Chemistry", "Material Science"],
        ["Scientific Research", "Laboratory Skills",
         "Mathematics", "Problem Solving"],
        ["Lab Assistant", "Research Assistant",
         "Quality Control Analyst"],
        ["Physics Research Intern", "Chemistry Lab Intern"],
        ["Laboratory Technician", "Research Assistant",
         "Quality Control Executive"]
    ),

    "Mathematics and Statistics": make_career(
        ["Applied Mathematics", "Statistics",
         "Probability", "Data Analysis"],
        ["Mathematics", "Statistics", "Excel",
         "Analytical Thinking", "Problem Solving"],
        ["Statistical Assistant", "Data Analyst",
         "Research Assistant"],
        ["Data Analytics Intern", "Statistics Intern"],
        ["Junior Data Analyst", "Statistical Assistant",
         "Research Assistant"]
    ),

    "Biological Sciences": make_career(
        ["Botany", "Zoology", "Genetics",
         "Ecology", "Biological Research"],
        ["Biology", "Research", "Observation",
         "Laboratory Skills"],
        ["Biology Research Assistant",
         "Botany Assistant", "Zoology Assistant"],
        ["Biology Research Intern", "Lab Intern"],
        ["Research Assistant", "Laboratory Assistant"]
    ),

    "Data Analytics": make_career(
        ["Excel", "Python for Data Analysis",
         "SQL Fundamentals", "Data Visualization"],
        ["Excel", "Python", "Statistics",
         "Data Interpretation", "Problem Solving"],
        ["Data Analyst", "Business Analyst",
         "Reporting Analyst"],
        ["Data Analyst Intern", "Business Analytics Intern"],
        ["Junior Data Analyst", "Reporting Executive",
         "Business Analyst"]
    ),
    "Artificial Intelligence": make_career(
        ["Python Programming", "AI Fundamentals",
         "Machine Learning", "Data Science"],
        ["Python", "Logical Thinking", "Mathematics",
         "Data Analysis", "Problem Solving"],
        ["AI Developer", "Machine Learning Assistant",
         "Data Analyst"],
        ["AI Intern", "Machine Learning Intern",
         "Data Science Intern"],
        ["Junior Python Developer", "AI Associate",
         "Data Analyst"]
    ),

    "Software and Web Development": make_career(
        ["Python Programming", "HTML and CSS",
         "JavaScript", "Web Development"],
        ["Programming", "HTML", "CSS", "JavaScript",
         "Problem Solving"],
        ["Web Developer", "Software Developer",
         "Frontend Developer"],
        ["Web Development Intern", "Software Development Intern"],
        ["Junior Web Developer", "Frontend Developer",
         "Software Developer"]
    ),

    "Cybersecurity": make_career(
        ["Cybersecurity Fundamentals", "Computer Networks",
         "Linux Fundamentals", "Information Security"],
        ["Networking", "Computer Skills", "Problem Solving",
         "Security Awareness"],
        ["Security Analyst Trainee",
         "Cybersecurity Assistant",
         "IT Support Executive"],
        ["Cybersecurity Intern", "Network Security Intern"],
        ["Junior Security Analyst", "IT Security Assistant"]
    ),

    "Robotics and Electronics": make_career(
        ["Robotics Fundamentals", "Electronics",
         "Embedded Systems", "Programming"],
        ["Logical Thinking", "Electronics",
         "Programming", "Problem Solving"],
        ["Robotics Assistant", "Electronics Technician",
         "Embedded Systems Assistant"],
        ["Robotics Intern", "Electronics Intern"],
        ["Junior Robotics Technician",
         "Electronics Assistant"]
    ),

    "Healthcare": make_career(
        ["Healthcare Fundamentals", "Human Anatomy",
         "Healthcare Management", "Public Health"],
        ["Communication", "Patient Support",
         "Organisation", "Teamwork"],
        ["Healthcare Administrator",
         "Healthcare Assistant",
         "Public Health Assistant"],
        ["Healthcare Intern", "Hospital Administration Intern"],
        ["Healthcare Coordinator",
         "Hospital Administration Assistant"]
    ),

    "Pharmacy": make_career(
        ["Pharmaceutical Sciences", "Pharmacology",
         "Pharmaceutical Chemistry", "Drug Safety"],
        ["Scientific Knowledge", "Attention to Detail",
         "Communication", "Research"],
        ["Pharmacy Assistant", "Pharmaceutical Research Assistant",
         "Drug Safety Assistant"],
        ["Pharmacy Intern", "Pharmaceutical Intern"],
        ["Pharmacy Assistant", "Pharmaceutical Associate"]
    ),

    "Nursing": make_career(
        ["Nursing Fundamentals", "Human Anatomy",
         "Patient Care", "Community Health"],
        ["Communication", "Patient Care",
         "Teamwork", "Observation"],
        ["Nursing Professional", "Community Health Nurse",
         "Clinical Nurse"],
        ["Nursing Student Clinical Placement"],
        ["Nursing Professional", "Community Health Nurse"]
    ),

    "Nutrition and Dietetics": make_career(
        ["Nutrition Fundamentals", "Food Science",
         "Dietetics", "Public Health Nutrition"],
        ["Communication", "Nutrition Knowledge",
         "Research", "Planning"],
        ["Nutrition Assistant", "Dietetic Assistant",
         "Nutrition Research Assistant"],
        ["Nutrition Intern", "Food Science Intern"],
        ["Nutrition Assistant", "Food Quality Assistant"]
    ),

    "Medical Laboratory Technology": make_career(
        ["Clinical Laboratory Science", "Medical Microbiology",
         "Hematology", "Clinical Biochemistry"],
        ["Laboratory Techniques", "Observation",
         "Scientific Analysis", "Accuracy"],
        ["Medical Laboratory Technologist",
         "Laboratory Assistant"],
        ["Medical Laboratory Intern"],
        ["Laboratory Assistant",
         "Medical Laboratory Technologist"]
    ),

    "Education and Teaching": make_career(
        ["Teaching Fundamentals", "Educational Psychology",
         "Communication Skills", "Subject Specialisation"],
        ["Communication", "Patience", "Presentation",
         "Planning", "Leadership"],
        ["Teaching Assistant", "Education Coordinator",
         "Academic Support Assistant"],
        ["Teaching Intern", "Education Intern"],
        ["Teaching Assistant", "Academic Coordinator"]
    ),

    "Psychology": make_career(
        ["Introduction to Psychology", "Developmental Psychology",
         "Social Psychology", "Research Methods"],
        ["Communication", "Research", "Observation",
         "Critical Thinking"],
        ["Psychology Research Assistant",
         "Human Resources Assistant",
         "Student Support Assistant"],
        ["Psychology Intern", "Research Intern"],
        ["Research Assistant", "HR Assistant"]
    ),

    "Law": make_career(
        ["Introduction to Law", "Legal Research",
         "Constitutional Law", "Legal Writing"],
        ["Research", "Communication", "Critical Thinking",
         "Reading and Writing"],
        ["Legal Assistant", "Legal Research Assistant",
         "Paralegal"],
        ["Legal Intern", "Law Office Intern"],
        ["Legal Assistant", "Paralegal",
         "Legal Research Assistant"]
    ),

    "Journalism and Content Creation": make_career(
        ["Journalism Fundamentals", "Content Writing",
         "Digital Media", "Communication"],
        ["Writing", "Research", "Storytelling",
         "Communication", "Editing"],
        ["Content Writer", "Journalism Assistant",
         "Media Assistant"],
        ["Content Writing Intern", "Media Intern"],
        ["Junior Content Writer", "Editorial Assistant",
         "Media Executive"]
    ),

    "Government and Public Administration": make_career(
        ["Indian Constitution", "Public Administration",
         "General Studies", "Current Affairs"],
        ["Communication", "General Knowledge",
         "Research", "Time Management"],
        ["Public Administration Assistant",
         "Research Assistant", "Administrative Assistant"],
        ["Public Policy Intern", "Administration Intern"],
        ["Administrative Assistant",
         "Research Assistant"]
    ),

    "Entrepreneurship": make_career(
        ["Entrepreneurship Development", "Business Planning",
         "Digital Marketing", "Financial Management"],
        ["Leadership", "Planning", "Communication",
         "Financial Literacy", "Problem Solving"],
        ["Business Owner", "Startup Coordinator",
         "Business Development Executive"],
        ["Startup Intern", "Business Development Intern"],
        ["Business Development Executive",
         "Startup Operations Assistant"]
    )
}


# Match selected interests with available career paths
INTEREST_MAP = {
    "Marketing": ["Digital Marketing", "Business Management"],
    "Digital Marketing": ["Digital Marketing"],
    "Entrepreneurship": ["Entrepreneurship", "Business Management"],
    "Business Management": ["Business Management"],
    "Finance": ["Finance and Accounting"],
    "Accounting": ["Finance and Accounting"],
    "Banking": ["Finance and Accounting"],
    "Economics": ["Finance and Accounting", "Business Management"],
    "Technology": ["Technology"],
    "Data Analytics": ["Data Analytics", "Technology"],
    "Design": ["Design and Creativity"],
    "Fashion Design": ["Design and Creativity"],
    "Content Creation": [
        "Journalism and Content Creation",
        "Design and Creativity",
        "Digital Marketing"
    ],
    "Biotechnology": ["Biotechnology"],
    "Microbiology": ["Microbiology"],
    "Biochemistry": ["Biochemistry"],
    "Forensic Science": ["Forensic Science"],
    "Environmental Science": ["Environmental Science"],
    "Physics": ["Physics and Chemistry"],
    "Chemistry": ["Physics and Chemistry"],
    "Mathematics": ["Mathematics and Statistics"],
    "Zoology": ["Biological Sciences"],
    "Botany": ["Biological Sciences"],
    "Software Development": ["Software and Web Development"],
    "Artificial Intelligence": ["Artificial Intelligence"],
    "Cybersecurity": ["Cybersecurity"],
    "Web Development": ["Software and Web Development"],
    "Robotics": ["Robotics and Electronics"],
    "Healthcare": ["Healthcare"],
    "Pharmacy": ["Pharmacy"],
    "Nursing": ["Nursing"],
    "Nutrition and Dietetics": ["Nutrition and Dietetics"],
    "Medical Laboratory Technology": ["Medical Laboratory Technology"],
    "Psychology": ["Psychology"],
    "Education": ["Education and Teaching"],
    "Law": ["Law"],
    "Journalism": ["Journalism and Content Creation"],
    "Government Jobs": ["Government and Public Administration"],
    "Finance and Accounting": ["Finance and Accounting"],
    "Business Management": ["Business Management"],
    "Data Analysis": ["Data Analytics"],
    "Graphic Design": ["Design and Creativity"]
}
# Match custom interests using keywords
def match_custom_interest(custom_interest):

    interest = custom_interest.lower()

    keyword_map = {
        "marketing": ["Digital Marketing", "Business Management"],
        "advertising": ["Digital Marketing"],
        "business": ["Business Management"],
        "entrepreneur": ["Entrepreneurship", "Business Management"],
        "finance": ["Finance and Accounting"],
        "bank": ["Finance and Accounting"],
        "account": ["Finance and Accounting"],
        "tax": ["Finance and Accounting"],
        "technology": ["Technology"],
        "programming": ["Technology", "Software and Web Development"],
        "coding": ["Software and Web Development"],
        "computer": ["Technology"],
        "python": ["Technology"],
        "data": ["Data Analytics"],
        "cybersecurity": ["Cybersecurity"],
        "artificial intelligence": ["Artificial Intelligence"],
        "robotics": ["Robotics and Electronics"],
        "design": ["Design and Creativity"],
        "fashion": ["Design and Creativity"],
        "graphic": ["Design and Creativity"],
        "content": ["Journalism and Content Creation"],
        "writing": ["Journalism and Content Creation"],
        "biotechnology": ["Biotechnology"],
        "microbiology": ["Microbiology"],
        "biochemistry": ["Biochemistry"],
        "forensic": ["Forensic Science"],
        "environment": ["Environmental Science"],
        "biology": ["Biological Sciences"],
        "zoology": ["Biological Sciences"],
        "botany": ["Biological Sciences"],
        "physics": ["Physics and Chemistry"],
        "chemistry": ["Physics and Chemistry"],
        "mathematics": ["Mathematics and Statistics"],
        "statistics": ["Mathematics and Statistics"],
        "health": ["Healthcare"],
        "pharmacy": ["Pharmacy"],
        "nursing": ["Nursing"],
        "nutrition": ["Nutrition and Dietetics"],
        "laboratory": ["Medical Laboratory Technology"],
        "psychology": ["Psychology"],
        "teaching": ["Education and Teaching"],
        "education": ["Education and Teaching"],
        "law": ["Law"],
        "journalism": ["Journalism and Content Creation"],
        "government": ["Government and Public Administration"]
    }

    matched = []

    for keyword, careers in keyword_map.items():
        if keyword in interest:
            matched.extend(careers)

    return list(dict.fromkeys(matched))


# Home page
@app.route("/")
def home():
    return render_template("index.html")


# Personal information page
@app.route("/profile")
def profile():
    return render_template("profile.html")


# Submit personal information
@app.route("/submit", methods=["POST"])
def submit():

    name = request.form.get("name", "").strip()
    age = request.form.get("age", "")
    education = request.form.get("education_level", "")
    department = request.form.get("department", "")
    course = request.form.get("course", "")
    other_course = request.form.get("other_course", "").strip()
    year = request.form.get("year", "")

    interests = request.form.getlist("interest")
    other_interest = request.form.get(
        "other_interest", ""
    ).strip()

    skills = request.form.getlist("skills")
    other_skill = request.form.get(
        "other_skill", ""
    ).strip()

    if other_course:
        course = other_course

    # Add custom interest and skill
    if other_interest:
        interests = [
            item for item in interests if item != "Other"
        ]
        interests.append(other_interest)

    if other_skill:
        skills = [
            item for item in skills if item != "Other"
        ]
        skills.append(other_skill)

    # Remove duplicate selections
    interests = list(dict.fromkeys(interests))
    skills = list(dict.fromkeys(skills))

    # Find career recommendations
    recommendations = []

    for interest in interests:

        matched_careers = INTEREST_MAP.get(interest)

        if matched_careers is None:
            matched_careers = match_custom_interest(interest)

        recommendations.extend(matched_careers)

    # Remove duplicate recommendations
    recommendations = list(dict.fromkeys(recommendations))

    # General recommendations if no match is found
    if not recommendations:
        recommendations = [
            "Business Management",
            "Digital Marketing",
            "Technology"
        ]

    # Prepare skills advice
    skills_advice = []

    for career in recommendations:
        if career in CAREER_DATA:
            skills_advice.extend(
                CAREER_DATA[career]["skills"]
            )

    skills_advice = list(dict.fromkeys(skills_advice))

    # Save student information
    session["user"] = {
        "name": name,
        "age": age,
        "education": education,
        "department": department,
        "course": course,
        "year": year,
        "interest": interests,
        "skills": skills
    }

    session["recommendations"] = recommendations

    return render_template(
        "result.html",
        name=name,
        age=age,
        education=education,
        interest=", ".join(interests),
        skills=", ".join(skills),
        recommendations=recommendations,
        skills_advice=skills_advice
    )


# Explore career roadmap
@app.route("/explore", methods=["GET", "POST"])
def explore():

    recommendations = session.get(
        "recommendations",
        ["Digital Marketing"]
    )

    if request.method == "POST":
        selected_career = (
            request.form.get("selected_career")
            or request.form.get("career")
        )
    else:
        selected_career = request.args.get(
            "career",
            recommendations[0]
        )

    if selected_career not in CAREER_DATA:
        selected_career = recommendations[0]

    if selected_career not in CAREER_DATA:
        selected_career = "Digital Marketing"

    data = CAREER_DATA[selected_career]

    return render_template(
        "explore.html",
        career=selected_career,
        courses=data["courses"],
        skills=data["skills"],
        roles=data["roles"],
        internships=data["internships"],
        jobs=data["jobs"]
    )


# Career details
@app.route("/details")
def details():

    career = request.args.get("career")

    if career not in CAREER_DATA:
        career = "Digital Marketing"

    data = CAREER_DATA[career]

    return render_template(
        "details.html",
        career=career,
        career_details=data,
        courses=data["courses"],
        skills=data["skills"],
        roles=data["roles"],
        internships=data["internships"],
        jobs=data["jobs"]
    )


# Courses and skills page
@app.route("/courses")
def courses():

    career = request.args.get("career")

    if career not in CAREER_DATA:
        recommendations = session.get(
            "recommendations",
            ["Digital Marketing"]
        )
        career = recommendations[0]

    if career not in CAREER_DATA:
        career = "Digital Marketing"

    data = CAREER_DATA[career]

    return render_template(
        "courses.html",
        career=career,
        courses=data["courses"],
        skills=data["skills"]
    )


# Job and internship opportunities
@app.route("/jobs")
def jobs():

    career = request.args.get("career")

    if career not in CAREER_DATA:
        recommendations = session.get(
            "recommendations",
            ["Digital Marketing"]
        )
        career = recommendations[0]

    if career not in CAREER_DATA:
        career = "Digital Marketing"

    data = CAREER_DATA[career]

    return render_template(
        "jobs.html",
        career=career,
        jobs=data["jobs"],
        internships=data["internships"],
        roles=data["roles"]
    )


if __name__ == "__main__":
   if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5001)),
        debug=False
    )
