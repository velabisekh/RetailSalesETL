
from fastapi import APIRouter, Depends, HTTPException, Query

from api.database import get_db_pool
from api.schemas.sales import SalesResponse
from api.services import sales_service


router = APIRouter(
    prefix="/sales",
    tags=["Sales"]
)


@router.get("/", response_model=list[SalesResponse])
async def get_all_sales(
    region: str | None = None,
    category: str | None = None,
    limit: int = Query(default=100, ge=1, le=1000),
    offset: int = Query(default=0, ge=0),
    pool=Depends(get_db_pool)
):
    return await sales_service.get_sales(
        pool=pool,
        region=region,
        category=category,
        limit=limit,
        offset=offset
    )


@router.get("/{transaction_id}", response_model=SalesResponse)
async def get_sale_by_id(
    transaction_id: str,
    pool=Depends(get_db_pool)
):
    sale = await sales_service.get_sale(
        pool, transaction_id
    )

    if sale is None:
        raise HTTPException(
            status_code=404,
            detail="Sale transaction not found"
        )

    return sale
