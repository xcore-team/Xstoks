from typing import Optional, Sequence
from sqlalchemy import select, or_
from .base import BaseRepository
from ..models.supplier import Supplier

class SupplierRepository(BaseRepository[Supplier]):
    model = Supplier

    async def get_active(self) -> Sequence[Supplier]:
        result = await self.session.execute(
            select(Supplier).where(Supplier.is_active.is_(True))
        )
        return result.scalars().all()

    async def get_by_name(self, name: str) -> Optional[Supplier]:
        result = await self.session.execute(
            select(Supplier).where(Supplier.name == name)
        )
        return result.scalar_one_or_none()

    async def search(self, term: str) -> Sequence[Supplier]:
        pattern = f"%{term}%"
        result = await self.session.execute(
            select(Supplier).where(
                or_(
                    Supplier.name.ilike(pattern),
                    Supplier.email.ilike(pattern),
                    Supplier.contact.ilike(pattern),
                )
            )
        )
        return result.scalars().all()
