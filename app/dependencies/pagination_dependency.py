from fastapi import Query


def get_pagination(
    page: int = Query(ge=1, default=1), pageSize: int = Query(ge=1, default=5)
):
    return page, pageSize
