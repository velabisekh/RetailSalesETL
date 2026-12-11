
from fastapi import APIRouter, Depends

from api.database import get_db_pool
from api.schemas.sales import (
    SalesSummary,
    CategorySales,
    RegionSales,
    MonthlySales
)
from api.services import sales_service


router = APIRouter(
    prefix="/analytics",
    tags=["Analytics"]
)


@router.get("/summary", response_model=SalesSummary)
async def get_sales_summary(
    pool=Depends(get_db_pool)
):
    return await sales_service.get_summary(pool)


@router.get("/category", response_model=list[CategorySales])
async def get_category_analytics(
    pool=Depends(get_db_pool)
):
    return await sales_service.get_category_sales(pool)


@router.get("/region", response_model=list[RegionSales])
async def get_region_analytics(
    pool=Depends(get_db_pool)
):
    return await sales_service.get_region_sales(pool)


@router.get("/monthly", response_model=list[MonthlySales])
async def get_monthly_analytics(
    pool=Depends(get_db_pool)
):
    return await sales_service.get_monthly_sales(pool)
