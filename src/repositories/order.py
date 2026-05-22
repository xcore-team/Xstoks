from typing import Optional, Sequence
from datetime import datetime
from sqlalchemy import select, func
from sqlalchemy.orm import joinedload
from .base import BaseRepository
from ..models.order import Order, OrderItem
from ..models.enums import OrderStatus

class OrderRepository(BaseRepository[Order]):
    model = Order

    async def get_by_number(self, order_number: str) -> Optional[Order]:
        result = await self.session.execute(
            select(Order)
            .where(Order.order_number == order_number)
            .options(joinedload(Order.items).joinedload(OrderItem.product))
        )
        return result.scalar_one_or_none()

    async def get_by_status(self, status: OrderStatus) -> Sequence[Order]:
        result = await self.session.execute(
            select(Order)
            .where(Order.status == status)
            .options(joinedload(Order.supplier))
            .order_by(Order.order_date.desc())
        )
        return result.scalars().all()

    async def get_by_supplier(self, supplier_id: int) -> Sequence[Order]:
        result = await self.session.execute(
            select(Order)
            .where(Order.supplier_id == supplier_id)
            .order_by(Order.order_date.desc())
        )
        return result.scalars().all()

    async def get_pending(self) -> Sequence[Order]:
        return await self.get_by_status(OrderStatus.PENDING)

    async def next_order_number(self) -> str:
        """Generates a unique order number: ORD-YYYYMM-XXXX."""
        prefix = f"ORD-{datetime.utcnow().strftime('%Y%m')}-"
        result = await self.session.execute(
            select(func.count()).select_from(Order)
            .where(Order.order_number.like(f"{prefix}%"))
        )
        count = result.scalar_one_or_none() or 0
        return f"{prefix}{count + 1:04d}"
