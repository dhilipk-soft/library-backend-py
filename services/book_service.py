# app/services/book_service.py

from app.models.book import Book

class BookService:

    def __init__(self, repo):
        self.repo = repo

    def create_book(self, data):
        book = Book(
            title=data.title,
            author=data.author,
            publish_date=data.publish_date,
            total_copies=data.total_copies,
            available_copies=data.total_copies,  # important logic
            category_id=data.category_id,
            library_id=data.library_id
        )

        return self.repo.create(book)