from typing import Optional, Sequence

from sqlalchemy.ext.asyncio import AsyncSession

from ..models.supplier import Supplier
from ..repositories.supplier import SupplierRepository


class SupplierService:
    def __init__(self, session: AsyncSession):
        self.repository = SupplierRepository(session)

    async def register_supplier(self, data: dict) -> Supplier:
        supplier = Supplier(**data)
        return await self.repository.save(supplier)

    async def list_active(self) -> Sequence[Supplier]:
        return await self.repository.get_active()

    async def search(self, term: str) -> Sequence[Supplier]:
        return await self.repository.search(term)
