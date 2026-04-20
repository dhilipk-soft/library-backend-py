# app/api/routes/book_routes.py

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.schemas.book_schema import BookCreate, BookResponse
from app.services.book_service import BookService
from app.repositories.book_repository import BookRepository
from app.db.database import get_db

router = APIRouter()

@router.post("/", response_model=BookResponse)
def create_book(book: BookCreate, db: Session = Depends(get_db)):
    repo = BookRepository(db)
    service = BookService(repo)

    return service.create_book(book)