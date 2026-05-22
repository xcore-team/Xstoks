from pydantic import BaseModel, ConfigDict
from datetime import datetime
from typing import List, Optional
from decimal import Decimal
from ..models.enums import OrderStatus

class OrderItemBase(BaseModel):
    product_id: int
    quantity: int
    unit_price: Decimal

class OrderItemRead(OrderItemBase):
    id: int
    model_config = ConfigDict(from_attributes=True)

class OrderCreate(BaseModel):
    supplier_id: int
    items: List[OrderItemBase]

class OrderRead(BaseModel):
    id: int
    order_number: str
    supplier_id: int
    status: OrderStatus
    order_date: datetime
    total_amount: Decimal
    items: List[OrderItemRead]
    
    model_config = ConfigDict(from_attributes=True)
