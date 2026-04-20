# app/models/member.py
from sqlalchemy import Column, String, DateTime
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
import uuid

from app.db.base import Base

class Member(Base):
    __tablename__ = "members"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    role = Column(String, nullable=False)

    full_name = Column(String)
    email = Column(String, unique=True)
    phone = Column(String)

    password_hash = Column(String, nullable=False)
    refresh_token = Column(String)
    refresh_token_expiry_time = Column(DateTime)

    loans = relationship("Loan", back_populates="member")
    libraries = relationship("LibraryMember", back_populates="member")