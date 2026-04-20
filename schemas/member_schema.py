# app/schemas/member_schema.py

from pydantic import BaseModel, EmailStr
from uuid import UUID

class MemberCreate(BaseModel):
    full_name: str
    email: EmailStr
    password: str

class MemberResponse(BaseModel):
    id: UUID
    full_name: str
    email: str

    class Config:
        from_attributes = True 