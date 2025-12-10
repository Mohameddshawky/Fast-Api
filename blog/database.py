from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from traitlets import This

engine=create_engine('sqlite:///./blog.db',
                    connect_args={"check_same_thread": False})


SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()



def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
#Your file does:

#Creates database connection → engine

#Creates session to talk to DB → SessionLocal

#Creates base class for models → Base

#This is the standard setup for FastAPI + SQLAlchemy.