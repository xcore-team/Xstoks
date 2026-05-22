from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel, ConfigDict

from ..models.enums import ShipmentStatus


class LocationBase(BaseModel):
    name: str
    address: Optional[str] = None
    type: str = "warehouse"


class LocationCreate(LocationBase): ...


class LocationRead(LocationBase):
    id: int
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)


class ShipmentItemBase(BaseModel):
    product_id: int
    quantity: int


class ShipmentCreate(BaseModel):
    source_id: int
    dest_id: int
    items: List[ShipmentItemBase]


class ShipmentRead(BaseModel):
    id: int
    shipment_number: str
    source_location_id: int
    destination_location_id: int
    status: ShipmentStatus
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)
