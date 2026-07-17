from sqlalchemy import Column, String, Integer,  DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship
from backend.database import Base
from datetime import datetime, timezone
import uuid



class User(Base):
    __tablename__ = "users"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))

    resumes = relationship("Resume", back_populates="user")



class Resume(Base):
    __tablename__ = "resumes"

    id = Column(Integer, primary_key=True)
    filename = Column(String)
    filepath = Column(String)

    analysis = Column(Text)

    uploaded_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))

    user_id = Column(String, ForeignKey("users.id"))

    user = relationship("User", back_populates="resumes")
