# app/schemas/book_schema.py

from pydantic import BaseModel
from datetime import datetime
from uuid import UUID

class BookBase(BaseModel):
    title: str
    author: str
    publish_date: datetime
    total_copies: int

class BookCreate(BookBase):
    library_id: UUID
    category_id: UUID

class BookResponse(BookBase):
    id: UUID
    available_copies: int

    class Config:
        from_attributes = True   # Important (ORM support)