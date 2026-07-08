from fastapi import APIRouter, Depends, Query

from app.dependencies.db_dependency import get_db
from app.dependencies.pagination_dependency import get_pagination
from app.schemas.book_schemas import BookCreateRequest, BookPagination, BookResponse
from app.services import book_service

router = APIRouter()


@router.post("/books", response_model=BookResponse)
async def create_book(data: BookCreateRequest, db=Depends(get_db)):
    return await book_service.create_book(data, db)


@router.get("/books", response_model=BookPagination)
async def get_all_books(
    pagination=Depends(get_pagination),
    db=Depends(get_db),
):
    page, pageSize = pagination
    return await book_service.get_all_books(page, pageSize, db)
