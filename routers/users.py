from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from database import get_db
from pydantic_schema import createuser,showuser
import database_model
from hashing import Hash


router = APIRouter(
    prefix="/users",
    tags=["Users"]
)

#API for user

"TO FETCH ALL THE USERS"
@router.get('/')
def all_users(db:Session =Depends(get_db)):
    user =db.query(database_model.User).all()
    return user


"TO LOGIN"
@router.post('/') #response_model = showuser
def create_user(user_data: createuser, db: Session = Depends(get_db)):
    print("RAW REQUEST BODY:", user_data)                      # print full object
    print("PASSWORD VALUE:", user_data.password)               # value
    print("PASSWORD TYPE:", type(user_data.password))          # type
    print("PASSWORD LENGTH:", len(str(user_data.password))) 

    hashed_password = Hash.bcrypt(user_data.password)
    new_user = database_model.User(
        name=user_data.name,
        email=user_data.email,
        password=hashed_password,
        roll = user_data.roll
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


#Delete USERS BY ID
@router.delete('/{id}')
def del_user(id,db:Session =Depends(get_db)):
    db.query(database_model.User).filter(database_model.User.id == id).delete(synchronize_session = False)
    db.commit()
    return 'Deleted'