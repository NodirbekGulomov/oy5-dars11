from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, Field


class BookCreateRequest(BaseModel):
    nomi: str
    muallif: str
    narxi: Decimal


class BookResponse(BaseModel):
    id: int
    nomi: str
    muallif: str
    narxi: Decimal
    create_at: datetime


class BookPagination(BaseModel):
    items: list[BookResponse]
    page: int
    pageSize: int
    total: int
    total: int
