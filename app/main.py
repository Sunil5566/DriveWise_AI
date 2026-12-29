from fastapi import FastAPI, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session
from sqlalchemy import text

from app.database.connection import get_db
from app.routers import admin
from app.routers import auth

app = FastAPI()


# Register routers
app.include_router(admin.router)
app.include_router(auth.router)


class Student(BaseModel):
    name: str
    age: int
    email: str


@app.get("/")
def home():
    return {"message": "Welcome to home page."}


@app.post("/student")
def create_stu(student: Student):
    return {
        "message": "Student Created Successfully",
        "name": student.name,
        "age": student.age,
        "email": student.email
    }


@app.get("/database-test")
def database_test(db: Session = Depends(get_db)):
    result = db.execute(text("SELECT 1"))

    return {
        "message": "FastAPI connected to PostgreSQL successfully!",
        "result": result.scalar()
    }