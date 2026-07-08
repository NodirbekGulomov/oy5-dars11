from datetime import datetime
from decimal import Decimal

from sqlalchemy import DateTime, Numeric, func
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class Book(Base):
    __tablename__ = "books"

    id: Mapped[int] = mapped_column(primary_key=True)
    nomi: Mapped[str]
    muallif: Mapped[str]
    narxi: Mapped[Decimal] = mapped_column(Numeric(19, 2))
    create_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
