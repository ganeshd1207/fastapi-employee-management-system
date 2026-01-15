from fastapi import APIRouter, Depends, HTTPException, status
from pydantic_schema import LoginSchema
from database import get_db
from sqlalchemy.orm import Session
import database_model
from hashing import Hash
from routers.jwt_token import create_access_token
from fastapi.security import OAuth2PasswordRequestForm


router = APIRouter(
    prefix="/Login",
    tags=["Authenticator"]
)

@router.post('/')
def login(userlogin:OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)):
    user = db.query(database_model.User).filter(database_model.User.email == userlogin.username).first()

    if not user:
        raise HTTPException(status_code=404, detail="User not Found")

    if not Hash.verify(user.password, userlogin.password):
        raise HTTPException(status_code=401, detail="Invalid Password")

    if user.roll not in ["HR", "Manager"]:
        raise HTTPException(
            status_code=403,
            detail="Only HR or manager users can login"
        )

    access_token = create_access_token(data={"sub": user.email,"roll":user.roll})

    return {
        "msg": "Login Successful",
        "access_token": access_token,
        "token_type": "bearer",
        "user": {
            "id": user.id,
            "name": user.name,
            "email": user.email
        }
    }


@router.post('/user')
def user_login(userlogin: LoginSchema, db: Session = Depends(get_db)):
    user = db.query(database_model.User).filter(
        database_model.User.email == userlogin.email
    ).first()

    if not user:
        raise HTTPException(status_code=404, detail="User not Found")

    if not Hash.verify(user.password, userlogin.password):
        raise HTTPException(status_code=401, detail="Invalid Password")

    access_token = create_access_token(data={"sub": user.email})

    return {
        "msg": "Login Successful",
        "access_token": access_token,
        "token_type": "bearer",
        "user": {
            "id": user.id,
            "name": user.name,
            "email": user.email
        }
    }
