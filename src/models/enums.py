from enum import Enum

class MovementType(Enum):
    IN = "in"
    OUT = "out"
    RETURN = "return"
    ADJUSTMENT = "adjustment"
    TRANSFER = "transfer"

class OrderStatus(Enum):
    PENDING = "pending"
    CONFIRMED = "confirmed"
    RECEIVED = "received"
    CANCELLED = "cancelled"

class ShipmentStatus(Enum):
    PREPARING = "preparing"
    IN_TRANSIT = "in_transit"
    DELIVERED = "delivered"
    CANCELLED = "cancelled"
