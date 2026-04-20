# app/models/loan.py
from sqlalchemy import Column, DateTime, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
import uuid

from app.db.base import Base

class Loan(Base):
    __tablename__ = "loans"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)

    book_id = Column(UUID(as_uuid=True), ForeignKey("books.id"))
    member_id = Column(UUID(as_uuid=True), ForeignKey("members.id"))

    issue_date = Column(DateTime, nullable=False)
    due_time = Column(DateTime, nullable=False)
    return_date = Column(DateTime)

    book = relationship("Book", back_populates="loans")
    member = relationship("Member", back_populates="loans")