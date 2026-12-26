from pydantic import BaseModel, Field
from datetime import date
from decimal import Decimal

class CleanedProducts(BaseModel):
    product_id: str
    product_name: str
    category: str
    brand: str
    original_price: Decimal = Field(gt=Decimal("0"), max_digits=10, decimal_places=2)
    discount_percent: int
    discount_amount: Decimal = Field(gt=Decimal("0"), max_digits=10, decimal_places=2)
    selling_price: Decimal = Field(gt=Decimal("0"), max_digits=10, decimal_places=2)
    stock_quantity: int = Field(gt=0)
    weight_kg: Decimal = Field(gt=Decimal("0"), max_digits=10, decimal_places=2)
    avg_rating: Decimal = Field(gt=Decimal("0"), max_digits=10, decimal_places=2)
    total_review: int = Field(gt=0)
    processed_at: date
