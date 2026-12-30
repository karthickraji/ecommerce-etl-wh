from pydantic import BaseModel, Field
from datetime import date

class CleanedCustomers(BaseModel):
    customer_id: str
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
    processed_at: date 