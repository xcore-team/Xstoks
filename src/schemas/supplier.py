from pydantic import BaseModel, ConfigDict, EmailStr
from datetime import datetime
from typing import Optional

class SupplierBase(BaseModel):
    name: str
    contact: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    address: Optional[str] = None
    is_active: bool = True

class SupplierCreate(SupplierBase):
    pass

class SupplierUpdate(BaseModel):
    name: Optional[str] = None
    contact: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    address: Optional[str] = None
    is_active: Optional[bool] = None

class SupplierRead(SupplierBase):
    id: int
    created_at: datetime
    
    model_config = ConfigDict(from_attributes=True)
