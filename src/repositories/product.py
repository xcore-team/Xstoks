from typing import Optional, Sequence
from sqlalchemy import select, func, and_, or_
from sqlalchemy.orm import joinedload
from .base import BaseRepository
from ..models.product import Product

class ProductRepository(BaseRepository[Product]):
    model = Product

    async def get_by_reference(self, reference: str) -> Optional[Product]:
        result = await self.session.execute(
            select(Product).where(Product.reference == reference)
        )
        return result.scalar_one_or_none()

    async def get_active(self) -> Sequence[Product]:
        result = await self.session.execute(
            select(Product)
            .where(Product.is_active.is_(True))
            .options(joinedload(Product.category), joinedload(Product.supplier))
        )
        return result.scalars().all()

    async def get_by_category(self, category_id: int) -> Sequence[Product]:
        result = await self.session.execute(
            select(Product).where(
                and_(Product.category_id == category_id, Product.is_active.is_(True))
            )
        )
        return result.scalars().all()

    async def get_low_stock(self) -> Sequence[Product]:
        """Products with stock <= alert threshold."""
        result = await self.session.execute(
            select(Product).where(
                and_(
                    Product.is_active.is_(True),
                    Product.quantity_in_stock <= Product.alert_threshold,
                    Product.quantity_in_stock > 0,
                )
            )
        )
        return result.scalars().all()

    async def get_out_of_stock(self) -> Sequence[Product]:
        """Products with zero stock."""
        result = await self.session.execute(
            select(Product).where(
                and_(Product.is_active.is_(True), Product.quantity_in_stock == 0)
            )
        )
        return result.scalars().all()

    async def search(self, term: str) -> Sequence[Product]:
        pattern = f"%{term}%"
        result = await self.session.execute(
            select(Product).where(
                and_(
                    Product.is_active.is_(True),
                    or_(
                        Product.name.ilike(pattern),
                        Product.reference.ilike(pattern),
                        Product.description.ilike(pattern),
                    ),
                )
            )
        )
        return result.scalars().all()

    async def total_stock_value(self) -> float:
        """Total stock value (quantity * purchase price)."""
        result = await self.session.execute(
            select(func.sum(Product.quantity_in_stock * Product.purchase_price))
            .where(Product.is_active.is_(True))
        )
        val = result.scalar_one_or_none()
        return float(val or 0)
