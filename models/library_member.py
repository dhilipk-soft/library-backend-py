# app/models/library_member.py
from sqlalchemy import Column, ForeignKey, Date
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from app.db.base import Base

class LibraryMember(Base):
    __tablename__ = "library_members"

    library_id = Column(UUID(as_uuid=True), ForeignKey("libraries.id"), primary_key=True)
    member_id = Column(UUID(as_uuid=True), ForeignKey("members.id"), primary_key=True)

    joined_on = Column(Date)

    library = relationship("Library", back_populates="members")
    member = relationship("Member", back_populates="libraries")