# backend/schemas.py

from pydantic import BaseModel
from typing import Optional

class ProductEntry(BaseModel):
    product_name: str
    category: str
    ingredients: Optional[str] = None
    origin: Optional[str] = None
    certifications: Optional[str] = None
