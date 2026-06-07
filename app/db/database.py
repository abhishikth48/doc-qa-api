from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
from app.config import settings

engine = create_engine(settings.database_url)   #connects sqlalchemy to postgres

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()   #base class all the models inherits from here

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
