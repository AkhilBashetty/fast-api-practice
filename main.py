from fastapi import FastAPI , HTTPException
from pydantic import BaseModel

app=FastAPI()
temp=[]

class Student(BaseModel):
    name:str
    age:int
    course:str

@app.post("/students")
def add_students(student:Student):
    temp.append(student)
    return temp
#@app.get("/students")
#def get_students():
#    return temp

@app.get("/students/{std_id}")
def get_students(std_id: int):
    if std_id < 1 or std_id >len(temp):
        raise HTTPException(status_code=404,detail="Student not found")
    return temp[std_id-1]

@app.put("/students/{std_id}")
def update_student(std_id: int, student: Student):

    if std_id < 1 or std_id > len(temp):
        raise HTTPException(status_code=404, detail="Student not found")

    temp[std_id - 1] = student

    return {
        "message": "Student updated successfully",
        "student": temp[std_id - 1]
    }

