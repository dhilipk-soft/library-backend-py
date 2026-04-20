# app/repositories/book_repository.py

from app.models.book import Book

class BookRepository:

    def __init__(self, db):
        self.db = db

    def create(self, book: Book):
        self.db.add(book)
        self.db.commit()
        self.db.refresh(book)
        return book