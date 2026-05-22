from .base import BaseRepository
from ..models.inventory_level import InventoryLevel
from sqlalchemy import select, and_
from typing import Optional

class InventoryLevelRepository(BaseRepository[InventoryLevel]):
    model = InventoryLevel

    async def get_by_product_and_location(self, product_id: int, location_id: int) -> Optional[InventoryLevel]:
        result = await self.session.execute(
            select(InventoryLevel).where(
                and_(
                    InventoryLevel.product_id == product_id,
                    InventoryLevel.location_id == location_id
                )
            )
        )
        return result.scalar_one_or_none()
