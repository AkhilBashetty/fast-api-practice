#import the fastapi
from fastapi import FastAPI,HTTPException
from pydantic import BaseModel #To validate the data


app=FastAPI()

class Student(BaseModel):
    name:str
    age:int
    course:str

#To add  the data into the server--->POST
students=[]

@app.post("/student")
def student_details(student :Student):
    students.append(student)
    return students

#TO read the data from the server ---> GET

@app.get("/student/{std_id}")
def get_student(std_id:int):

    if std_id < 1 or std_id > len(students):

        raise HTTPException(status_code=404,detail="std_id is not valid ")

    return students[std_id-1]

#To update the data in the server -->PUT

@app.put("/students/{std_id}")
def update_std(std_id:int,student:Student):
    if std_id < 1 or std_id > len(students):
        raise HTTPException(status_code=404,detail="std_id is not valid ")
    students[std_id-1]=student

    return {
        "message" : "Successfully Updated",
        "student":students[std_id-1]
    }

#To delete the student
@app.delete("/students/{std_id}")
def delete(std_id: int):
    if std_id < 1 or std_id > len(students):
            raise HTTPException(status_code=404,detail="std_id is not valid ")
    deleted_std=students.pop(std_id-1)
    return {
         "message": "Student  deleted Successfully",
         "student": deleted_std
    }






