from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from routers.jwt_token import verify_access_token
from sqlalchemy.orm import Session
from database import get_db
import database_model

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="Login")

def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    token_data = verify_access_token(token)
   
    if token_data is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Invalid or expired token")
       
    user = db.query(database_model.User).filter(database_model.User.email == token_data.email).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    return user
