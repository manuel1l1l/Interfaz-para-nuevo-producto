from pydantic import BaseModel
from uuid import UUID
from datetime import datetime
from typing import Optional

class ProductCreate(BaseModel):
    name: str
    quantity: int
    ingreso_date: str
    min_stock: int
    max_stock: int

class ProductUpdate(BaseModel):
    name: Optional[str] = None
    quantity: Optional[int] = None
    ingreso_date: Optional[str] = None
    min_stock: Optional[int] = None
    max_stock: Optional[int] = None

class productOut(BaseModel):
    id: UUID
    name: str
    quantity: int
    ingreso_date: str  
    min_stock: int
    max_stock: int
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class ProductList(BaseModel):
    items: list[productOut]