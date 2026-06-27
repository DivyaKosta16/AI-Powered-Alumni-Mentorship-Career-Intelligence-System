from sqlalchemy import Column, Integer, String
from database import Base
from pydantic import BaseModel

class ChatRequest(BaseModel):
    question: str

class StudentDB(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    branch = Column(String)
    year = Column(String)
    skills = Column(String)
    career_goal = Column(String)


class AlumniDB(Base):
    __tablename__ = "alumni"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    company = Column(String)
    position = Column(String)
    skills = Column(String)