
from api.repository import sales_repository as repository


async def get_sales(
    pool,
    region=None,
    category=None,
    limit=100,
    offset=0
):
    return await repository.fetch_sales(
        pool=pool,
        region=region,
        category=category,
        limit=limit,
        offset=offset
    )


async def get_sale(pool, transaction_id):
    return await repository.fetch_sale_by_id(
        pool, transaction_id
    )


async def get_summary(pool):
    return await repository.fetch_summary(pool)


async def get_category_sales(pool):
    return await repository.fetch_category_sales(pool)


async def get_region_sales(pool):
    return await repository.fetch_region_sales(pool)


async def get_monthly_sales(pool):
    return await repository.fetch_monthly_sales(pool)
