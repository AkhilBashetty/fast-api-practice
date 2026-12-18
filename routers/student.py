from fastapi import APIRouter,Depends,HTTPException
from database import get_db
from model import  StudentRequest,StudentResponse


router=APIRouter(prefix='/students',tags=["Students"])

#GET ---->Retrive all student
@router.get('/')
def get_students(conn=Depends(get_db)):
    cursor=conn.cursor()
    cursor.execute("""
            select * from student
""")
    result=cursor.fetchall()
    cursor.close()
    conn.close()
    return result


#GET --->Retrive one student
@router.get("/{student_id}")
def get_student(student_id :int,conn=Depends(get_db)):
    cursor=conn.cursor()
    cursor.execute(
        "select * from student where id=%s",(student_id))
    result=cursor.fetchone()
    cursor.close()

    if result is None:
        raise HTTPException(status_code=404,detail="Student not found")
    return result

#POSt -->Add student detials
@router.post('/',response_model=StudentResponse)
def add_student(student:StudentRequest,conn=Depends(get_db)):
    cursor=conn.cursor()
    query=""" insert into student(name,age,course) values(%s,%s,%s)  """
    values=(student.name,student.age,student.course)
    cursor.execute(query,values)
    conn.commit()
    student_id=cursor.lastrowid
    cursor.close()
    return {
        "id":student_id,
        "name":student.name,
        "age":student.age,
        "course":student.course
    }
""" 
#PUT -->Update the data
@router.put('/{student_id}')
def update_student(student_id :int,student :Student,conn=Depends(get_db)):
    cursor=conn.cursor()
    query=""  
           update student
           set name=%s,age=%s,course=%s
           where id=%s             
     ""
    values=(student.name,student.age,student.course,student_id)
    cursor.execute(query,values)
    cursor.commit()

    if cursor.rowcount ==0:
        cursor.close()
        raise HTTPException(status_code=404,detail="Student not found")
    cursor.close()
    return {"message":"student updated Successfull"}
"""
@router.delete('/{student_id}')
def delete_student(student_id :int,conn=Depends(get_db)):
    cursor=conn.cursor()
    query=""" 
        delete from student
        where id=%s            
"""
    values=(student_id)
    cursor.execute(query,values)
    conn.commit()

    if cursor.rowcount ==0:
        cursor.close()
        return HTTPException(status_code=404,detail="Student not found")
    cursor.close()
    return {"message":"Student deleted Sucessfully"}

