from pydantic import BaseModel


class PaginationData(BaseModel):
    page: int
    pageSize: int
