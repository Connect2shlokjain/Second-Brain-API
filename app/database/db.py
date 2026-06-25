"""
Database configuration.

This module creates the SQLAlchemy engine, session, and base class
used throughout the application.
"""

from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

from app.core.config import settings


# SQLite Engine
engine = create_engine(
    settings.DATABASE_URL,
    connect_args={"check_same_thread": False}  # Required for SQLite
)

# Session Factory
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# Base Model
Base = declarative_base()


def get_db():
    """
    Dependency for FastAPI.
    Creates a database session and closes it automatically.
    """
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()