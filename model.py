from pydantic import BaseModel,Field

class StudentRequest(BaseModel):
    name:str
    age:int=Field(ge=18,le=50)
    course:str |None=None


class StudentResponse(BaseModel):
    id:int
    name:str
    age:int=Field(ge=18,le=50)
    course:str | None=None

class UserRegister(BaseModel):
    email:str
    password:str
