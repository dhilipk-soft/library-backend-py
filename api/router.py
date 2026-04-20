# app/api/router.py

from fastapi import APIRouter
from app.api.routes import book_routes

router = APIRouter()
router.include_router(book_routes.router, prefix="/books", tags=["Books"])