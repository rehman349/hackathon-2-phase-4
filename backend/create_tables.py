import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from sqlmodel import SQLModel
from database import engine
from models import *  # Import all models to register them with SQLModel

def create_db_and_tables():
    """Create database tables for all models."""
    SQLModel.metadata.create_all(bind=engine)

if __name__ == "__main__":
    create_db_and_tables()
    print("Database tables created successfully!")