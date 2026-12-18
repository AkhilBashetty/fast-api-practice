from fastapi import FastAPI,Depends,HTTPException,APIRouter
from model import UserRegister
from pwdlib import PasswordHash
from database import get_db



#All endpoints in this router will start with /auth.
router=APIRouter(prefix='/auth',tags=['Authentication'])

password_hash=PasswordHash.recommended()

@router.post("/register")
def register_user(user:UserRegister,conn=Depends(get_db)):

    cursor=conn.cursor()

    #First check if email is present
    query= """  select id  from user where email=%s """
    cursor.execute(query,(user.email,))
    exp=cursor.fetchone()

    if exp:
        cursor.close()
        raise HTTPException(status_code=409,detail="email already registered")

    
    #generate password hash

    hashed_password=password_hash.hash(user.password)

    #insert into user table
    query="""  insert into user(email,hashed_password) values(%s,%s)"""
    values=(user.email,hashed_password)
    cursor.execute(query,values)
    conn.commit()

    #user_id
    user_id=cursor.lastrowid
    cursor.close()
    return {
        "message":"User Registered Successfuly...",
        "id":user_id,
        "email":user.email,
        "role":"user"
    }
