from pydantic import BaseModel,Field
from typing import Optional


class empCreate(BaseModel):
    emp_name: str
    emp_number: str
    emp_Department: str
    user_id:int

class showuser(BaseModel):
    name:str
    email:str
    #empCreate: list

    class config():
        orm_mode = True

class LoginSchema(BaseModel):
    email : str | None = None
    password:str

   
class createuser(BaseModel):
    name:str
    email:str
    password:str = Field(max_length=72)
    roll:str


class showempCreate(BaseModel):
    emp_name: str
    emp_number: str
    emp_Department: str
    owner:showuser

    class config():
        orm_mode = True 

class token(BaseModel):
    access_token:str
    token_type:str


class tokenData(BaseModel):
    email: Optional[str] = None
    roll : str
