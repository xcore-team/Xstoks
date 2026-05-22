from sqlalchemy.ext.asyncio import AsyncSession
from ..repositories.category import CategoryRepository
from ..models.category import Category
from typing import Sequence, Optional

class CategoryService:
    def __init__(self, session: AsyncSession):
        self.repository = CategoryRepository(session)

    async def create_category(self, name: str, description: Optional[str] = None) -> Category:
        category = Category(name=name, description=description)
        return await self.repository.save(category)

    async def get_all(self) -> Sequence[Category]:
        return await self.repository.get_all()

    async def get_by_id(self, id: int) -> Optional[Category]:
        return await self.repository.get_by_id(id)
