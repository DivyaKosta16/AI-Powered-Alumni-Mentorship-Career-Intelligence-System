import streamlit as st
import requests
import pandas as pd

st.set_page_config(
    page_title="Alumni Nexus AI",
    page_icon="🚀",
    layout="wide"
)

st.sidebar.title("🚀 Alumni Nexus AI")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Student Registration",
        "Student Profile",
        "Career Prediction",
        "Company Match",
        "Placement Prediction",
        "Skill Gap",
        "AI Chatbot",
        "Resume Analyzer",
        "Mentor Matching",
        "Interview Questions",
        "Learning Path"
    ]
)

# ==========================
# Dashboard
# ==========================

if page == "Dashboard":

    st.title("🚀 Alumni Nexus AI")
    st.subheader(
        "Smart Alumni Networking & Career Intelligence Platform"
    )

    try:
        students = requests.get(
            "http://127.0.0.1:8000/students"
        ).json()

        total_students = len(students)

    except:
        total_students = 0

    try:
        alumni = requests.get(
            "http://127.0.0.1:8000/alumni"
        ).json()

        total_alumni = len(alumni)

    except:
        total_alumni = 0

    col1, col2, col3, col4, col5 = st.columns(5)

    with col1:
        st.metric("Students", total_students)

    with col2:
        st.metric("Alumni", total_alumni)

    with col3:
       st.metric("Placement", "85%")

    with col4:
       st.metric("Mentors", "25")

    with col5:
        st.metric("Companies", "40")

    st.markdown("---")

    st.header("🤖 AI Features")

    st.success("Career Prediction")
    st.success("Mentor Matching")
    st.success("Placement Prediction")
    st.success("Skill Gap Analysis")
    st.success("Company Match")

    st.markdown("---")

    st.header("📈 Industry Trends")

    chart_data = pd.DataFrame(
        {
            "Role": [
                "AI Engineer",
                "ML Engineer",
                "Data Scientist",
                "MLOps Engineer",
                "Web Developer"
            ],
            "Demand": [
                95,
                90,
                85,
                75,
                60
            ]
        }
    )

    st.bar_chart(
        chart_data.set_index("Role")
    )

# ==========================
# Student Registration
# ==========================

elif page == "Student Registration":

    st.title("🎓 Student Registration")

    name = st.text_input(
        "Student Name",
        key="student_name"
    )

    branch = st.text_input(
        "Branch",
        key="student_branch"
    )

    year = st.text_input(
        "Year",
        key="student_year"
    )

    skills = st.text_input(
        "Skills",
        key="student_skills"
    )

    if st.button(
        "Register Student",
        key="register_btn"
    ):

        response = requests.post(
            "http://127.0.0.1:8000/register",
            json={
                "name": name,
                "branch": branch,
                "year": year,
                "skills": skills
            }
        )

        st.success(
            response.json()["message"]
        )
# ==========================
# Student Profile
# ==========================

elif page == "Student Profile":

    st.title("👨‍🎓 Student Profiles")

    try:
        students = requests.get(
            "http://127.0.0.1:8000/students"
        ).json()

        if len(students) == 0:
            st.warning("No students found.")

        else:

            for student in students:

                st.subheader(student["name"])

                st.write(
                    f"🎓 Branch: {student['branch']}"
                )

                if "year" in student:
                    st.write(
                        f"📚 Year: {student['year']}"
                    )

                if "skills" in student:
                    st.write(
                        f"💻 Skills: {student['skills']}"
                    )

                st.markdown("---")

    except:
        st.error("Backend not running.")


# ==========================
# Career Prediction
# ==========================

elif page == "Career Prediction":

    st.title("🚀 AI Career Prediction")

    student_id = st.number_input(
        "Enter Student ID",
        min_value=1,
        step=1,
        key="career"
    )

    if st.button(
        "Predict Career",
        key="career_btn"
    ):

        response = requests.get(
            f"http://127.0.0.1:8000/career/{student_id}"
        )

        result = response.json()

        if "recommended_career" in result:

            st.success(
                result["recommended_career"]
            )

            st.metric(
                "Confidence",
                result["confidence"]
            )

        else:

            st.error(
                result["message"]
            )


# ==========================
# Company Match
# ==========================

elif page == "Company Match":

    st.title("🏢 AI Company Match")

    student_id = st.number_input(
        "Student ID",
        min_value=1,
        key="company"
    )

    if st.button(
        "Find Companies",
        key="company_btn"
    ):

        response = requests.get(
            f"http://127.0.0.1:8000/company-match/{student_id}"
        )

        result = response.json()

        if "companies" in result:

            for company in result["companies"]:

                st.write(
                    f"{company['company']} → {company['match']}"
                )

        else:

            st.error(
                "No companies found."
            )        
# ==========================
# AI Chatbot
# ==========================

elif page == "AI Chatbot":

    st.title("🤖 AI Career Chatbot")

    question = st.text_input(
        "Ask your career question:",
        key="chat_question"
    )

    if st.button(
        "Ask AI",
        key="chatbot_btn"
    ):

        response = requests.post(
            "http://127.0.0.1:8000/chatbot",
            json={
                "question": question
            }
        )

        result = response.json()

        st.success(
            result["answer"]
        )


# ==========================
# Resume Analyzer
# ==========================

elif page == "Resume Analyzer":

    st.title("📄 AI Resume Analyzer")

    uploaded_file = st.file_uploader(
        "Upload Resume PDF",
        type=["pdf"],
        key="resume_upload"
    )

    if uploaded_file is not None:

        files = {
            "file": (
                uploaded_file.name,
                uploaded_file,
                "application/pdf"
            )
        }

        response = requests.post(
            "http://127.0.0.1:8000/resume-analysis",
            files=files
        )

        result = response.json()

        st.success(
            "Resume Analyzed Successfully"
        )

        st.write("### ATS Score")
        st.metric(
            "Score",
            result["ATS Score"]
        )

        st.write("### Skills Found")
        st.write(
            result["detected_skills"]
        )

        if "missing_skills" in result:

            st.write("### Missing Skills")

            st.write(
                result["missing_skills"]
            )


# ==========================
# Placement Prediction
# ==========================

elif page == "Placement Prediction":

    st.title("🎯 AI Placement Prediction")

    student_id = st.number_input(
        "Enter Student ID",
        min_value=1,
        key="placement"
    )

    if st.button(
        "Predict Placement",
        key="placement_btn"
    ):

        response = requests.get(
            f"http://127.0.0.1:8000/placement/{student_id}"
        )

        result = response.json()

        st.metric(
            "Placement Probability",
            result["placement_probability"]
        )

        st.success(
            result["status"]
        )


# ==========================
# Skill Gap Analysis
# ==========================

elif page == "Skill Gap":

    st.title("📊 AI Skill Gap Analysis")

    student_id = st.number_input(
        "Enter Student ID",
        min_value=1,
        key="skillgap"
    )

    if st.button(
        "Analyze Skills",
        key="skillgap_btn"
    ):

        response = requests.get(
            f"http://127.0.0.1:8000/skill-gap/{student_id}"
        )

        result = response.json()

        if "recommended_skills" in result:

            st.write(
                "### Missing Skills"
            )

            for skill in result["recommended_skills"]:
                st.warning(skill)

        elif "missing_skills" in result:

            st.write(
                "### Missing Skills"
            )

            for skill in result["missing_skills"]:
                st.warning(skill)

        else:

            st.error(
                result["message"]
            )


# ==========================
# Mentor Matching
# ==========================

elif page == "Mentor Matching":

    st.title("👨‍🏫 AI Mentor Matching")

    student_id = st.number_input(
        "Enter Student ID",
        min_value=1,
        key="mentor"
    )

    if st.button(
        "Find Mentor",
        key="mentor_btn"
    ):

        response = requests.get(
            f"http://127.0.0.1:8000/mentor/{student_id}"
        )

        result = response.json()

        if "mentor" in result:

            st.success(
                f"Mentor: {result['mentor']}"
            )

            st.write(
                f"Domain: {result['domain']}"
            )

        else:

            st.error(
                result["message"]
            )

# ==========================
# Interview Questions
# ==========================

elif page == "Interview Questions":

    st.title("🎤 AI Interview Questions")

    student_id = st.number_input(
        "Enter Student ID",
        min_value=1,
        key="interview"
    )

    if st.button(
        "Generate Questions",
        key="interview_btn"
    ):

        response = requests.get(
            f"http://127.0.0.1:8000/interview/{student_id}"
        )

        result = response.json()

        st.subheader(
            f"Questions for {result['student']}"
        )

        for q in result["questions"]:
            st.write("✅", q)


# ==========================
# Learning Path
# ==========================

elif page == "Learning Path":

    st.title("📚 AI Learning Path")

    student_id = st.number_input(
        "Enter Student ID",
        min_value=1,
        key="learning"
    )

    if st.button(
        "Generate Learning Path",
        key="learning_btn"
    ):

        response = requests.get(
            f"http://127.0.0.1:8000/learning-path/{student_id}"
        )

        result = response.json()

        st.subheader(
            result["student"]
        )

        for course in result["recommended_courses"]:

            st.success(
                f"{course['course']} ({course['platform']})"
            )