from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

from app.config import DATABASE_URL

# check_same_thread=False is required for SQLite when used with FastAPI,
# since FastAPI may handle a request in a different thread than the one
# that created the connection.
engine = create_engine(
    DATABASE_URL, connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db():
    # Import models here so they are registered on Base.metadata
    # before create_all is called.
    from app import models  

    Base.metadata.create_all(bind=engine)