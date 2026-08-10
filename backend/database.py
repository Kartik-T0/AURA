from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
import chromadb
import os

DATABASE_URL = "sqlite:///./aura.db"

# SQLAlchemy setup
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# ChromaDB setup
CHROMA_DB_DIR = os.path.join(os.path.dirname(__file__), "chroma_db")
chroma_client = chromadb.PersistentClient(path=CHROMA_DB_DIR)
# The actual collection will be created/retrieved in the tools.py

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
