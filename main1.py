from fastapi import FastAPI,HTTPException,Depends
from pydantic import BaseModel,Field
from database import get_connection,get_db


app=FastAPI()

class Student(BaseModel):
    id:int
    name:str
    age:int =Field(ge=18,le=50)
    course:str

#Post end point
@app.post('/student')
def add_students(student:Student,conn=Depends(get_db)):
    #conn=get_connection()
    cursor=conn.cursor()
    query= """
        Insert into student(id,name,age,course)
            values(%s,%s,%s,%s)
"""
    values=(student.id,student.name,student.age,student.course)
    cursor.execute(query,values)
    conn.commit()
    cursor.close()
    conn.close()
    return {'message':'Student add Succefully...'}


#Get endpoint
@app.get('/student')
def get_students(conn=Depends(get_db)):
    #conn=get_connection()
    cursor=conn.cursor()
    query="select * from student"
    cursor.execute(query)
    result=cursor.fetchall()
    cursor.close()
    conn.close()
    return result

#put endpoint
@app.put('/student/{std_id}')
def update(std_id:int,student:Student,conn=Depends(get_db)):
    #conn=get_connection()
    cursor=conn.cursor()
    query="""  
        update student
        set  name= %s,age=%s,course=%s
        where id= %s

""" 
    values=(student.name,student.age,student.course,std_id)
    cursor.execute(query,values)
    conn.commit()
    if cursor.rowcount==0:
        cursor.close()
        conn.close()
        return {"message":"Student not found"}
    cursor.close()
    conn.close()
    return {"meassge":"Student updated successfully"}

#delete end point
@app.delete('/student{std_id}')
def delete_std(std_id:int,conn=Depends(get_db)):
    #conn=get_connection()
    cursor=conn.cursor()
    query=""" 
        delete from student
        where id=%s

"""
    values=(std_id)
    cursor.execute(query,values)
    conn.commit()
    if cursor.rowcount == 0:
        cursor.close()
        conn.close()
        return { "message":"std id is not found"}
    cursor.close()
    conn.close()
    return {"message":"Student is deleted successfully.."}










