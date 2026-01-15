from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column,Integer,String,ForeignKey
from sqlalchemy.orm import relationship

Base = declarative_base()

class User(Base):
    
    __tablename__ = 'users'

    id = Column(Integer, primary_key= True, index=True)
    name = Column(String)
    email = Column(String)
    password = Column(String)
    roll = Column(String)

    empolyees = relationship('Emp',back_populates= "owner") 

class Emp(Base):

    __tablename__ = "Empolyees"

    id = Column(Integer, primary_key= True, index=True)
    emp_name = Column(String)
    emp_number =Column(String)
    emp_Department =Column(String)
    
    user_id = Column(Integer,ForeignKey("users.id")) #FK added

    owner = relationship("User", back_populates="empolyees") #relationship back to user


