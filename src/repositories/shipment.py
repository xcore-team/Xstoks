from .base import BaseRepository
from ..models.shipment import Shipment, ShipmentItem
from sqlalchemy import select, func
from datetime import datetime

class ShipmentRepository(BaseRepository[Shipment]):
    model = Shipment

    async def next_shipment_number(self) -> str:
        prefix = f"SHP-{datetime.utcnow().strftime('%Y%m')}-"
        result = await self.session.execute(
            select(func.count()).select_from(Shipment)
            .where(Shipment.shipment_number.like(f"{prefix}%"))
        )
        count = result.scalar_one_or_none() or 0
        return f"{prefix}{count + 1:04d}"
