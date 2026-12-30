from pydantic import BaseModel, Field
from datetime import date, time
from decimal import Decimal

class RawSales(BaseModel):
    order_id: str = Field(
        pattern="^ORD\d{10}$"
    )
    customer_id: str = Field(
        pattern="^CUST\d{8}$"
    )
    product_id: str = Field(
        pattern="^PROD\d{6}$"
    )
    order_date: date
    order_time: time
    delivery_date: date
    quantity: int = Field(gt=0)
    unit_price: Decimal = Field(gt=Decimal("0"), max_digits=10, decimal_places=2)
    order_value: Decimal = Field(gt=Decimal("0"), max_digits=10, decimal_places=2)
    shipping_cost: Decimal = Field(gt=Decimal("0"), max_digits=10, decimal_places=2)
    coupon_code: str
    coupon_discount: Decimal = Field(gt=Decimal("0"), max_digits=10, decimal_places=2)
    total_amount: Decimal = Field(gt=Decimal("0"), max_digits=10, decimal_places=2)
    payment_mode: str
    order_status: str
    rating: int = 0
    review_text: str = "NA"
    city: str
    state: str
    customer_age: int = Field(gt=0)
    customer_age_group: str
    ingested_at: date | None = None