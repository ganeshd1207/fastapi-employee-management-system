from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine

url = "postgresql://postgres:5432@localhost:5432/blog"
engine =create_engine("postgresql://postgres:5432@localhost:5432/blog")
session = sessionmaker(autocommit=False, autoflush=False,bind =engine)


def get_db(): #dependency injuction
    db = session()
    try:
        yield db
    finally:
        db.close()