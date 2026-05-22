from pydantic import BaseModel, ConfigDict, Field
from datetime import datetime
from typing import Optional, List
from decimal import Decimal

class ProductBase(BaseModel):
    reference: str
    name: str
    description: Optional[str] = None
    purchase_price: Decimal = Field(ge=0)
    sale_price: Decimal = Field(ge=0)
    alert_threshold: int = Field(default=10, ge=0)
    unit: str = "unit"
    category_id: Optional[int] = None
    supplier_id: Optional[int] = None
    is_active: bool = True

class ProductCreate(ProductBase):
    quantity_in_stock: Optional[int] = 0

class ProductUpdate(BaseModel):
    reference: Optional[str] = None
    name: Optional[str] = None
    description: Optional[str] = None
    purchase_price: Optional[Decimal] = None
    sale_price: Optional[Decimal] = None
    alert_threshold: Optional[int] = None
    unit: Optional[str] = None
    category_id: Optional[int] = None
    supplier_id: Optional[int] = None
    is_active: Optional[bool] = None

class ProductRead(ProductBase):
    id: int
    quantity_in_stock: int
    created_at: datetime
    updated_at: datetime
    
    model_config = ConfigDict(from_attributes=True)

class StockAdjustment(BaseModel):
    quantity: int = Field(gt=0)
    type: str # in, out, return, adjustment
    reason: Optional[str] = None
