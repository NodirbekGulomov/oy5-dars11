import math

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession
from app.db import Book
from app.schemas.book_schemas import BookCreateRequest
from app.schemas.pagination_schemas import PaginationData


async def create_book(data: BookCreateRequest, db: AsyncSession):
    book = Book(**data.model_dump())
    db.add(book)
    await db.commit()
    return book


async def get_all_books(page, pageSize: PaginationData, db: AsyncSession):
    result = await db.execute(
        select(Book).offset((page - 1) * pageSize).limit(pageSize)
    )
    items = result.scalars().all()

    res = await db.execute(select(func.count(Book.id)))
    total = res.scalar()

    return {
        "items": items,
        "page": page,
        "pageSize": pageSize,
        "total": total,
        "total": math.ceil(total / pageSize),
    }
