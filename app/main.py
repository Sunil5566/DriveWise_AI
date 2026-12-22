from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Student(BaseModel):
    name : str
    age : int
    email : str

@app.get("/")
def home():
    return{"message":"Welcome to home page."}

@app.post("/student")
def create_stu(student: Student):
    return{
        "message":"Student Created Successfully",
        "name" : student.name,
        "age" : student.age,
        "email" : student.email
    }




