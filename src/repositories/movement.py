from typing import Optional, Sequence
from datetime import datetime
from sqlalchemy import select, func, and_
from .base import BaseRepository
from ..models.movement import StockMovement
from ..models.enums import MovementType

class StockMovementRepository(BaseRepository[StockMovement]):
    model = StockMovement

    async def get_by_product(
        self,
        product_id: int,
        limit: int = 50,
    ) -> Sequence[StockMovement]:
        result = await self.session.execute(
            select(StockMovement)
            .where(StockMovement.product_id == product_id)
            .order_by(StockMovement.created_at.desc())
            .limit(limit)
        )
        return result.scalars().all()

    async def get_by_type(self, movement_type: MovementType) -> Sequence[StockMovement]:
        result = await self.session.execute(
            select(StockMovement).where(StockMovement.type == movement_type)
            .order_by(StockMovement.created_at.desc())
        )
        return result.scalars().all()

    async def get_by_period(
        self,
        start_date: datetime,
        end_date: datetime,
        product_id: Optional[int] = None,
    ) -> Sequence[StockMovement]:
        conditions = [
            StockMovement.created_at >= start_date,
            StockMovement.created_at <= end_date,
        ]
        if product_id:
            conditions.append(StockMovement.product_id == product_id)

        result = await self.session.execute(
            select(StockMovement)
            .where(and_(*conditions))
            .order_by(StockMovement.created_at.desc())
        )
        return result.scalars().all()

    async def stats_by_product(self, product_id: int) -> dict:
        """Total in/out for a product."""
        async def total(type_: MovementType) -> int:
            result = await self.session.execute(
                select(func.sum(StockMovement.quantity))
                .where(and_(
                    StockMovement.product_id == product_id,
                    StockMovement.type == type_,
                ))
            )
            r = result.scalar_one_or_none()
            return int(r or 0)

        return {
            "total_in":          await total(MovementType.IN),
            "total_out":         await total(MovementType.OUT),
            "total_return":      await total(MovementType.RETURN),
            "total_adjustment":  await total(MovementType.ADJUSTMENT),
        }
