
from datetime import date, datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict


class SalesResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    transaction_id: str
    sale_date: date
    customer_id: str | None = None
    product_id: str
    product_name: str
    category: str | None = None
    quantity: int
    unit_price: Decimal
    discount: Decimal
    total_amount: Decimal
    region: str | None = None
    payment_method: str | None = None
    created_at: datetime | None = None


class SalesSummary(BaseModel):
    total_transactions: int
    total_quantity: int
    total_revenue: Decimal
    average_order_value: Decimal


class CategorySales(BaseModel):
    category: str | None
    total_transactions: int
    total_quantity: int
    total_revenue: Decimal


class RegionSales(BaseModel):
    region: str | None
    total_transactions: int
    total_quantity: int
    total_revenue: Decimal


class MonthlySales(BaseModel):
    sale_month: str
    total_transactions: int
    total_revenue: Decimal
