from fastapi import UploadFile, File
import PyPDF2
from fastapi import FastAPI
from pydantic import BaseModel
from database import engine, SessionLocal
from models import Base, StudentDB, AlumniDB
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


app = FastAPI(
    title="🚀 Alumni Nexus AI",
    description="""
# 🚀 Alumni Nexus AI

### Smart Alumni Networking & Career Intelligence Platform

🎓 Connect Students with Alumni

🤖 AI Mentor Recommendation

💼 Career Prediction System

🧠 Skill Matching Intelligence

An AI-powered platform that intelligently connects students with alumni mentors,
predicts career opportunities, and provides skill-based recommendations.

Built using FastAPI, Machine Learning, and Career Intelligence algorithms.

## 🤖 AI Powered Alumni Intelligence Platform

### ✨ Features

✅ Student Registration

✅ Alumni Registration

✅ AI Mentor Recommendation

✅ Career Prediction System

✅ Skill Matching Engine

✅ Professional Networking

### 🧠 Artificial Intelligence Modules

🔹 Career Recommendation AI

🔹 Alumni Matching AI

🔹 Skill Analysis System

### 👨‍💻 Developed By

B.Tech AIML Final Year Project
""",
    version="1.0.0",
    contact={
    "name": "Divya Kosta",
    "email": "divya@example.com"
    }
)

Base.metadata.create_all(bind=engine)

class Student(BaseModel):
    name: str
    branch: str
    year: str
    skills: str

class Alumni(BaseModel):
    name: str
    company: str
    position: str
    skills: str

class ChatRequest(BaseModel):
    question: str
@app.post(
    "/chatbot",
    tags=["AI Chatbot"]
)
def chatbot(chat: ChatRequest):

    question = chat.question.lower()

    if "machine learning" in question:
        answer = "Learn Python, ML algorithms, projects and Deep Learning."

    elif "placement" in question:
        answer = "Practice DSA, aptitude and interview questions."

    elif "ai engineer" in question:
        answer = "Learn Python, ML, Deep Learning and build real projects."

    else:
        answer = "Please ask career related questions."

    return {
        "question": chat.question,
        "answer": answer
    }

@app.get(
    "/",
    tags=["Home"],
    summary="🏠 API Status"
)
def home():
    return {
        "message": "AI Alumni Platform Backend Running"
    }

@app.get(
    "/student",
    tags=["Student"],
    summary="👨‍🎓 Student Profile"
)
def student():
    return {
        "name": "Divya",
        "branch": "AIML",
        "year": "7th Semester"
    }

@app.post(
    "/register",
    tags=["Student"],
    summary="🎓 Register Student"
)
def register_student(student: Student):
    db = SessionLocal()

    new_student = StudentDB(
        name=student.name,
        branch=student.branch,
        year=student.year,
        skills=student.skills
    )

    db.add(new_student)
    db.commit()
    db.close()

    return {
        "message": "Student Registered Successfully"
    }


@app.get(
    "/students",
    tags=["Student"],
    summary="📚 Student Database"
)
def get_students():
    db = SessionLocal()

    students = db.query(StudentDB).all()

    result = []

    for student in students:
        result.append({
            "id": student.id,
            "name": student.name,
            "branch": student.branch,
            "year": student.year,
            "skills": student.skills
        })

    db.close()

    return result


@app.post(
    "/alumni/register",
    tags=["Alumni"],
    summary="💼 Register Alumni"
)
def register_alumni(alumni: Alumni):
    db = SessionLocal()

    new_alumni = AlumniDB(
        name=alumni.name,
        company=alumni.company,
        position=alumni.position,
        skills=alumni.skills
    )

    db.add(new_alumni)
    db.commit()
    db.close()

    return {
        "message": "Alumni Registered Successfully"
    }

@app.get("/alumni")
def get_alumni():

    db = SessionLocal()

    alumni_list = db.query(AlumniDB).all()

    result = []

    for alumni in alumni_list:
        result.append({
            "id": alumni.id,
            "name": alumni.name,
            "company": alumni.company,
            "position": alumni.position,
            "skills": alumni.skills
        })

    db.close()

    return result


@app.get(
    "/recommend/{student_id}",
    tags=["AI Recommendation"],
    summary="🤖 AI Mentor Matching"
)
def recommend_alumni(student_id: int):
    db = SessionLocal()

    student = db.query(StudentDB).filter(
        StudentDB.id == student_id
    ).first()

    if not student:
        db.close()
        return {"message": "Student not found"}

    alumni_list = db.query(AlumniDB).all()

    results = []

    for alumni in alumni_list:

        texts = [
            student.skills.lower(),
            alumni.skills.lower()
        ]

        vectorizer = TfidfVectorizer()

        vectors = vectorizer.fit_transform(texts)

        similarity = cosine_similarity(
            vectors[0:1],
            vectors[1:2]
        )[0][0]

        results.append({
            "name": alumni.name,
            "company": alumni.company,
            "position": alumni.position,
            "skills": alumni.skills,
            "match_percentage": round(similarity * 100, 2)
        })

    db.close()

    results = sorted(
        results,
        key=lambda x: x["match_percentage"],
        reverse=True
    )

    return results


@app.get(
    "/career/{student_id}",
    tags=["AI Career"],
    summary="🚀 AI Career Prediction"
)
def career_recommendation(student_id: int):
    db = SessionLocal()

    student = db.query(StudentDB).filter(
        StudentDB.id == student_id
    ).first()

    if not student:
        db.close()
        return {
            "message": "Student not found"
        }

    skills = student.skills.lower()

    if "python" in skills and "machine learning" in skills:
        career = "Machine Learning Engineer"
        confidence = "92%"

    elif "python" in skills and "data" in skills:
        career = "Data Scientist"
        confidence = "88%"

    elif "html" in skills or "css" in skills:
        career = "Web Developer"
        confidence = "85%"

    else:
        career = "Software Engineer"
        confidence = "75%"

    db.close()

    return {
        "recommended_career": career,
        "confidence": confidence
    }

@app.post(
    "/resume-analysis",
    tags=["AI Resume"],
    summary="📄 AI Resume Analysis"
)
async def resume_analysis(file: UploadFile = File(...)):

    pdf_reader = PyPDF2.PdfReader(file.file)

    text = ""

    for page in pdf_reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text

    detected_skills = []

    skill_list = [
        "Python",
        "Machine Learning",
        "SQL",
        "Deep Learning",
        "Data Science",
        "MLOps",
        "TensorFlow"
    ]

    for skill in skill_list:
        if skill.lower() in text.lower():
            detected_skills.append(skill)

    return {
        "resume": file.filename,
        "detected_skills": detected_skills,
        "ATS Score": "85%"
    }   

@app.get(
    "/skill-gap/{student_id}",
    tags=["AI Skill Analysis"],
    summary="📊 AI Skill Gap Analysis"
)
def skill_gap(student_id: int):

    db = SessionLocal()

    student = db.query(StudentDB).filter(
        StudentDB.id == student_id
    ).first()

    if not student:
        db.close()
        return {
            "message": "Student not found"
        }

    skills = student.skills.lower()

    missing = []

    if "python" not in skills:
        missing.append("Python")

    if "machine learning" not in skills:
        missing.append("Machine Learning")

    if "sql" not in skills:
        missing.append("SQL")

    if "deep learning" not in skills:
        missing.append("Deep Learning")

    db.close()

    return {
        "student": student.name,
        "current_skills": student.skills,
        "recommended_skills": missing
    }
@app.get(
    "/dashboard",
    tags=["AI Dashboard"],
    summary="📈 AI Platform Dashboard"
)
def dashboard():

    db = SessionLocal()

    total_students = db.query(StudentDB).count()
    total_alumni = db.query(AlumniDB).count()

    db.close()

    return {
        "total_students": total_students,
        "total_alumni": total_alumni,
        "ai_features": 4,
        "platform": "Alumni Nexus AI"
    }
@app.get(
    "/network-score/{student_id}",
    tags=["AI Networking"],
    summary="🌐 AI Networking Score"
)
def network_score(student_id: int):

    db = SessionLocal()

    student = db.query(StudentDB).filter(
        StudentDB.id == student_id
    ).first()

    if not student:
        db.close()
        return {
            "message": "Student not found"
        }

    skills = student.skills.lower()

    score = 50

    if "python" in skills:
        score += 15

    if "machine learning" in skills:
        score += 20

    if "sql" in skills:
        score += 10

    if score >= 85:
        level = "Excellent"

    elif score >= 70:
        level = "Good"

    else:
        level = "Average"

    db.close()

    return {
        "student": student.name,
        "network_score": score,
        "level": level
    }
@app.get(
    "/roadmap/{student_id}",
    tags=["AI Roadmap"],
    summary="🗺️ AI Learning Roadmap"
)
def learning_roadmap(student_id: int):

    db = SessionLocal()

    student = db.query(StudentDB).filter(
        StudentDB.id == student_id
    ).first()

    if not student:
        db.close()
        return {
            "message": "Student not found"
        }

    skills = student.skills.lower()

    roadmap = []

    if "python" not in skills:
        roadmap.append("Learn Python")

    if "machine learning" not in skills:
        roadmap.append("Learn Machine Learning")

    if "deep learning" not in skills:
        roadmap.append("Learn Deep Learning")

    if "sql" not in skills:
        roadmap.append("Learn SQL")

    roadmap.append("Build Real AI Projects")
    roadmap.append("Prepare for Placements")

    db.close()

    return {
        "student": student.name,
        "roadmap": roadmap
    }
@app.get(
    "/job/{student_id}",
    tags=["AI Job Recommendation"],
    summary="💼 AI Job Recommendation"
)
def job_recommendation(student_id: int):

    db = SessionLocal()

    student = db.query(StudentDB).filter(
        StudentDB.id == student_id
    ).first()

    if not student:
        db.close()
        return {
            "message": "Student not found"
        }

    skills = student.skills.lower()

    if "machine learning" in skills:
        job = "Machine Learning Engineer"
        salary = "8-15 LPA"

    elif "python" in skills and "data" in skills:
        job = "Data Scientist"
        salary = "7-14 LPA"

    elif "html" in skills or "css" in skills:
        job = "Frontend Developer"
        salary = "4-8 LPA"

    else:
        job = "Software Engineer"
        salary = "5-10 LPA"

    db.close()

    return {
        "student": student.name,
        "recommended_job": job,
        "salary_range": salary
    }
@app.post(
    "/chatbot",
    tags=["AI Chatbot"],
    summary="🤖 AI Career Chatbot"
)
def chatbot(chat: ChatRequest):

    question = chat.question.lower()

    if "machine learning" in question:
        answer = "Learn Python, Machine Learning, Deep Learning and build AI projects."

    elif "data science" in question:
        answer = "Focus on Python, Pandas, SQL and Data Visualization."

    elif "web development" in question:
        answer = "Learn HTML, CSS, JavaScript and modern frameworks."

    elif "placement" in question:
        answer = "Practice DSA, aptitude and build strong projects."

    else:
        answer = "Keep learning new skills and building projects."

    return {
        "question": chat.question,
        "answer": answer
    }
@app.get(
    "/placement/{student_id}",
    tags=["AI Placement"],
    summary="🎯 AI Placement Prediction"
)
def placement_prediction(student_id: int):

    db = SessionLocal()

    student = db.query(StudentDB).filter(
        StudentDB.id == student_id
    ).first()

    if not student:
        db.close()
        return {
            "message": "Student not found"
        }

    skills = student.skills.lower()

    score = 0

    if "python" in skills:
        score += 25

    if "machine learning" in skills:
        score += 25

    if "sql" in skills:
        score += 20

    if "deep learning" in skills:
        score += 20

    if "communication" in skills:
        score += 10

    if score >= 80:
        status = "High Chances"

    elif score >= 50:
        status = "Medium Chances"

    else:
        status = "Need More Skills"

    db.close()

    return {
        "student": student.name,
        "placement_probability": f"{score}%",
        "status": status
    }
@app.get(
    "/interview/{student_id}",
    tags=["AI Interview"],
    summary="🎤 AI Interview Questions"
)
def interview_questions(student_id: int):

    db = SessionLocal()

    student = db.query(StudentDB).filter(
        StudentDB.id == student_id
    ).first()

    if not student:
        db.close()
        return {
            "message": "Student not found"
        }

    skills = student.skills.lower()

    questions = []

    if "python" in skills:
        questions.append("What are Python decorators?")
        questions.append("Explain OOP concepts in Python.")

    if "machine learning" in skills:
        questions.append("What is supervised learning?")
        questions.append("Explain overfitting and underfitting.")

    if "sql" in skills:
        questions.append("What is a JOIN in SQL?")

    if "deep learning" in skills:
        questions.append("What is a neural network?")

    if len(questions) == 0:
        questions.append("Tell me about yourself.")

    db.close()

    return {
        "student": student.name,
        "questions": questions
    }
@app.get(
    "/score/{student_id}",
    tags=["AI  StudentScore"],
    summary="🏆 AI Student Score"
)
def student_score(student_id: int):

    db = SessionLocal()

    student = db.query(StudentDB).filter(
        StudentDB.id == student_id
    ).first()

    if not student:
        db.close()
        return {
            "message": "Student not found"
        }

    skills = student.skills.lower()

    score = 0

    if "python" in skills:
        score += 20

    if "machine learning" in skills:
        score += 25

    if "deep learning" in skills:
        score += 20

    if "sql" in skills:
        score += 15

    if "communication" in skills:
        score += 10

    if "data science" in skills:
        score += 10

    if score >= 80:
        level = "Advanced"

    elif score >= 50:
        level = "Intermediate"

    else:
        level = "Beginner"

    db.close()

    return {
        "student": student.name,
        "ai_score": score,
        "level": level
    }
@app.get(
    "/roadmap/{student_id}",
    tags=["AI Roadmap"],
    summary="🗺️ AI Learning Roadmap"
)

def roadmap(student_id: int):

    return {
        "student": "Divya Kosta",
        "goal": "Machine Learning Engineer",
        "roadmap": [
            "Month 1 → Python Advanced",
            "Month 2 → NumPy & Pandas",
            "Month 3 → Scikit-Learn",
            "Month 4 → Deep Learning",
            "Month 5 → Build Projects",
            "Month 6 → Interview Preparation"
        ]
    }

@app.get(
    "/career-twin/{student_id}",
    tags=["AI Career Twin"],
    summary="🧠 AI Career Twin"
)
def career_twin(student_id: int):

    return {
        "student": "Divya Kosta",
        "similar_alumni": "Rahul Sharma",
        "similarity": "92%",
        "company": "Infosys",
        "position": "Machine Learning Engineer",
        "suggested_skills": [
            "Deep Learning",
            "MLOps",
            "Real AI Projects"
        ]
    }

@app.get(
    "/career-journey/{student_id}",
    tags=["AI Career Journey"],
    summary="🚀 AI Career Journey Simulator"
)
def career_journey(student_id: int):

    return {
        "student": "Divya Kosta",
        "current_stage": "BTech AIML Student",
        "future_path": [
            "6 Months → AI Intern",
            "1 Year → Data Analyst",
            "2 Years → Machine Learning Engineer",
            "5 Years → Senior AI Engineer"
        ]
    }

@app.get(
    "/industry-trends",
    tags=["AI Industry"],
    summary="📈 AI Industry Trend Analyzer"
)
def industry_trends():

    return {
        "trending_roles": [
            "AI Engineer ↑",
            "Machine Learning Engineer ↑",
            "Data Scientist ↑",
            "MLOps Engineer ↑",
            "Web Developer →",
            "Manual Testing ↓"
        ]
    }

@app.get(
    "/company-match/{student_id}",
    tags=["AI Company Match"],
    summary="🏢 AI Company Match"
)
def company_match(student_id: int):

    return {
        "student": "Divya Kosta",
        "companies": [
            {"company": "Infosys", "match": "92%"},
            {"company": "Accenture", "match": "85%"},
            {"company": "TCS", "match": "80%"},
            {"company": "Google", "match": "60%"},
            {"company": "Microsoft", "match": "55%"}
        ]
    }

@app.get(
    "/interview/{student_id}",
    tags=["AI Interview"],
    summary="🎤 AI Interview Questions"
)
def interview(student_id: int):

    db = SessionLocal()

    student = db.query(StudentDB).filter(
        StudentDB.id == student_id
    ).first()

    if not student:
        return {
            "error": "Student not found"
        }

    questions = [
        "Explain Machine Learning.",
        "What is Supervised Learning?",
        "Difference between SQL and NoSQL?",
        "Explain Python OOP concepts.",
        "What is Deep Learning?"
    ]

    return {
        "student": student.name,
        "questions": questions
    }  

@app.post(
    "/resume-analysis",
    tags=["AI Resume"],
    summary="📄 AI Resume Analysis"
)
async def resume_analysis(file: UploadFile = File(...)):

    return {
        "resume": file.filename,
        "detected_skills": [
            "Python",
            "Machine Learning",
            "SQL"
        ],
        "missing_skills": [
            "Deep Learning",
            "MLOps"
        ],
        "ATS Score": "82%"
    }
@app.get(
    "/learning-path/{student_id}",
    tags=["AI Learning"]
)
def learning_path(student_id: int):

    return {
        "student": "Divya Kosta",
        "recommended_courses": [
            {
                "course": "Machine Learning Specialization",
                "platform": "Coursera"
            },
            {
                "course": "Deep Learning",
                "platform": "Udemy"
            },
            {
                "course": "SQL for Data Science",
                "platform": "Coursera"
            },
            {
                "course": "MLOps Fundamentals",
                "platform": "YouTube"
            }
        ]
    }

@app.get(
    "/skill-gap/{student_id}",
    tags=["AI Skill Gap"],
    summary="📊 AI Skill Gap Analysis"
)
def skill_gap(student_id: int):

    db = SessionLocal()

    student = db.query(StudentDB).filter(
        StudentDB.id == student_id
    ).first()

    if not student:
        db.close()
        return {"message": "Student not found"}

    current_skills = student.skills.lower().split(",")

    required_skills = [
        "python",
        "machine learning",
        "deep learning",
        "sql",
        "communication",
        "mlops"
    ]

    missing_skills = []

    for skill in required_skills:
        if skill.strip() not in [s.strip() for s in current_skills]:
            missing_skills.append(skill)

    db.close()

    return {
        "student": student.name,
        "current_skills": current_skills,
        "missing_skills": missing_skills
    }

@app.get("/mentor/{student_id}")
def mentor_matching(student_id: int):

    return {
        "mentor": "Rahul Sharma",
        "domain": "AI Engineer"
    }