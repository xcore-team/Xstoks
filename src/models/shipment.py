from datetime import datetime
from typing import List, Optional
from sqlalchemy import String, DateTime, ForeignKey, Enum
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .base import Base
from .enums import ShipmentStatus

class Shipment(Base):
    """Transport between locations (TMS)."""
    __tablename__ = "shipments"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    shipment_number: Mapped[str] = mapped_column(String(50), unique=True)
    
    source_location_id: Mapped[int] = mapped_column(ForeignKey("locations.id"))
    destination_location_id: Mapped[int] = mapped_column(ForeignKey("locations.id"))
    
    status: Mapped[ShipmentStatus] = mapped_column(Enum(ShipmentStatus), default=ShipmentStatus.PREPARING)
    
    departure_date: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)
    estimated_arrival_date: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)
    actual_arrival_date: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)
    
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    # Relations
    source_location: Mapped["Location"] = relationship("Location", foreign_keys=[source_location_id], back_populates="shipments_from")
    destination_location: Mapped["Location"] = relationship("Location", foreign_keys=[destination_location_id], back_populates="shipments_to")
    items: Mapped[List["ShipmentItem"]] = relationship("ShipmentItem", back_populates="shipment", cascade="all, delete-orphan")

class ShipmentItem(Base):
    """Items within a shipment."""
    __tablename__ = "shipment_items"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    shipment_id: Mapped[int] = mapped_column(ForeignKey("shipments.id"))
    product_id: Mapped[int] = mapped_column(ForeignKey("products.id"))
    quantity: Mapped[int] = mapped_column()

    # Relations
    shipment: Mapped["Shipment"] = relationship("Shipment", back_populates="items")
    product: Mapped["Product"] = relationship("Product")
