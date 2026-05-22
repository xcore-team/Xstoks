from datetime import datetime
from typing import List, Optional
from sqlalchemy import String, Text, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .base import Base

class Location(Base):
    """Warehouse or Store location."""
    __tablename__ = "locations"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(100), unique=True)
    address: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    type: Mapped[str] = mapped_column(String(50), default="warehouse") # warehouse, store, etc.
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    # Relations
    inventory_levels: Mapped[List["InventoryLevel"]] = relationship("InventoryLevel", back_populates="location")
    shipments_from: Mapped[List["Shipment"]] = relationship("Shipment", foreign_keys="[Shipment.source_location_id]", back_populates="source_location")
    shipments_to: Mapped[List["Shipment"]] = relationship("Shipment", foreign_keys="[Shipment.destination_location_id]", back_populates="destination_location")

    def __repr__(self) -> str:
        return f"<Location id={self.id} name='{self.name}'>"
