from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from dotenv import load_dotenv
import os

load_dotenv()  # loads credentials from .env

DATABASE_URL = "postgresql://postgres:gunjan02@localhost:5432/fastapi"  # e.g., postgresql://postgres:password@localhost:5432/expense_db
print("✅ DATABASE_URL =", DATABASE_URL)  # Debug line

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Session = SessionLocal()
Base = declarative_base()