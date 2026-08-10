from sqlalchemy import Column, Integer, String, DateTime, Text, Boolean
from datetime import datetime, timezone
from database import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    hashed_password = Column(String)

class Task(Base):
    __tablename__ = "tasks"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    course = Column(String, nullable=True)
    due_date = Column(DateTime, nullable=True)
    priority = Column(String, default="medium")  # low, medium, high
    status = Column(String, default="pending")   # pending, completed
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))

class Note(Base):
    __tablename__ = "notes"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    content_md = Column(Text)
    tags = Column(String, nullable=True) # JSON serialized list
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))
    updated_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc))

class NoteLink(Base):
    __tablename__ = "note_links"
    id = Column(Integer, primary_key=True, index=True)
    from_note_id = Column(Integer, index=True)
    to_note_id = Column(Integer, index=True)

class Flashcard(Base):
    __tablename__ = "flashcards"
    id = Column(Integer, primary_key=True, index=True)
    topic = Column(String, index=True)
    front = Column(Text, nullable=False)
    back = Column(Text, nullable=False)
    next_review_date = Column(DateTime, default=lambda: datetime.now(timezone.utc))
    interval = Column(Integer, default=0) # Days until next review
    ease_factor = Column(String, default="2.5") # Stored as string to keep it simple, or Float. Let's use String and cast. Actually Float is better. Let's use String for now.

class Expense(Base):
    __tablename__ = "expenses"
    id = Column(Integer, primary_key=True, index=True)
    amount = Column(String, nullable=False) # e.g. "12.50"
    category = Column(String, index=True)
    description = Column(String)
    date = Column(DateTime, default=lambda: datetime.now(timezone.utc))
