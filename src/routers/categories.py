from fastapi import APIRouter, status, HTTPException
from ..services.category import CategoryService
from ..schemas.category import CategoryCreate, CategoryUpdate, CategoryRead
from typing import List

def category_router(service: CategoryService):
    router = APIRouter(prefix="/categories", tags=["categories"])

    @router.get("/", response_model=List[CategoryRead], status_code=status.HTTP_200_OK)
    async def list_categories():
        return await service.get_all()

    @router.post("/", response_model=CategoryRead, status_code=status.HTTP_201_CREATED)
    async def create_category(data: CategoryCreate):
        return await service.create_category(**data.model_dump())

    @router.patch("/{category_id}", response_model=CategoryRead, status_code=status.HTTP_200_OK)
    async def update_category(category_id: int, data: CategoryUpdate):
        category = await service.repository.get_by_id(category_id)
        if not category:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Category not found")
        
        update_data = data.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(category, key, value)
        
        return await service.repository.save(category)

    @router.delete("/{category_id}", status_code=status.HTTP_204_NO_CONTENT)
    async def delete_category(category_id: int):
        category = await service.repository.get_by_id(category_id)
        if not category:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Category not found")
        await service.repository.delete(category)
        return None

    return router
