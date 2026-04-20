# app/models/library.py
from sqlalchemy import Column, String
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
import uuid

from app.db.base import Base

class Library(Base):
    __tablename__ = "libraries"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    library_name = Column(String, nullable=False)

    books = relationship("Book", back_populates="library")
    members = relationship("LibraryMember", back_populates="library")