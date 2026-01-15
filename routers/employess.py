from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
import database_model
from pydantic_schema import empCreate, showempCreate
#from routers.auth_oauth2 import get_current_user
from sqlalchemy.exc import SQLAlchemyError,IntegrityError,DataError
from fastapi import HTTPException
from routers.auth_roles import require_hr_user ,require_manager_or_hr
import logging


router = APIRouter(
    prefix="/emp",
    tags=["EMPLOYEES"])

logger = logging.getLogger(__name__)

#GET
@router.get("/")
def wlcm(db: Session = Depends(get_db),
    current_user: database_model.User = Depends(require_manager_or_hr)):
    print (current_user.__dict__)
    return db.query(database_model.Emp).all()

#POST
@router.post("/")
def create(emp_data: empCreate,db: Session = Depends(get_db), current_user: database_model.User = Depends(require_hr_user)):
    print(current_user.__dict__)
    try:
        new_emp = database_model.Emp(
        emp_name = emp_data.emp_name,
        emp_number = emp_data.emp_number,
        emp_Department = emp_data.emp_Department,
        user_id = emp_data.user_id
    )                
        db.add(new_emp)
        db.commit()
        db.refresh(new_emp)
        return new_emp
    
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="User already exists")
    
    except DataError:
        db.rollback()
        raise HTTPException(status_code=400,detail="Wrong datatype")

    except Exception as e:
        db.rollback()
        logger.error(f"Unknown server error: {str(e)}")
        raise HTTPException(
             status_code=500,
             detail= f"Server error"
        )

#DELETE
@router.delete('/{id}')
def del_emp(id,db:Session =Depends(get_db),current_user: database_model.User = Depends(require_hr_user)):
    print(current_user.__dict__)
    db.query(database_model.Emp).filter(database_model.Emp.id == id).delete(synchronize_session = False)
    db.commit()
    return 'Deleted'
























# @router.get('/user/{id}',response_model = list[showempCreate])
# def get_users_emps(id:int,db:Session = Depends(get_db)):
#     user = db.query(database_model.User).filter(database_model.User.id == id).first()
#     return user.empolyees




# #to show all data it by id
# @router.get('/{id}')
# def callby_id(id,db:Session =Depends(get_db)):
#     id_called = db.query(database_model.Emp).filter(database_model.Emp.id == id).first()
#     return id_called

