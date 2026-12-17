from pydantic import BaseModel, Field
from datetime import date
from decimal import Decimal

class Customers(BaseModel):
    customer_id: int
    customer_name: str
    gender: str
    age: int = Field(gt=0)
    age_group: str
    date_of_birth: date
    email: str
    phone: str
    city: str
    state: str
    pincode: int
    registration_date: date
    customer_tier: str
    total_orders: int = Field(gt=0)
    total_spent: Decimal = Field(gt=Decimal("0"), max_digits=10, decimal_places=2)

