"""
Shared database session helpers.

All services should import the same engine/session helpers from this module so
that they interact with a single SQLite database (`budget_app.db`).

Currently, Budget will be hardcoded constants and only single user is supported.
"""
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from contextlib import contextmanager
from database.models import Base

DATABASE_URL = "sqlite:///budget_app.db"

engine = create_engine(DATABASE_URL, echo=False)
SessionLocal = sessionmaker(bind=engine, expire_on_commit=False)

@contextmanager
def get_session():
    session = SessionLocal()
    try:
        yield session
        session.commit()
    except Exception as e:
        session.rollback()
        raise e
    finally:
        session.close()

def init_db():
    Base.metadata.create_all(bind=engine)