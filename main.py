from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Student(BaseModel):
    name: str
    branch: str
    year: str

@app.get("/")
def home():
    return {"message": "AI Alumni Platform Backend Running"}

@app.get("/student")
def student():
    return {
        "name": "Divya",
        "branch": "AIML",
        "year": "7th Semester"
    }

@app.post("/register")
def register_student(student: Student):
    return {
        "message": "Student Registered Successfully",
        "student": student
    }