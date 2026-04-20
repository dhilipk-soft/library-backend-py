# app/models/book.py
from sqlalchemy import Column, String, Integer, DateTime, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
import uuid

from app.db.base import Base

class Book(Base):
    __tablename__ = "books"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    title = Column(String, nullable=False)
    author = Column(String, nullable=False)
    publish_date = Column(DateTime, nullable=False)

    total_copies = Column(Integer, nullable=False)
    available_copies = Column(Integer, nullable=False)

    category_id = Column(UUID(as_uuid=True), ForeignKey("categories.id"))
    library_id = Column(UUID(as_uuid=True), ForeignKey("libraries.id"))

    # Relationships
    library = relationship("Library", back_populates="books")
    loans = relationship("Loan", back_populates="book")