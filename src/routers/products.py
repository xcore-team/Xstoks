from typing import List

from fastapi import APIRouter, HTTPException, status

from ..models.enums import MovementType
from ..schemas.product import ProductCreate, ProductRead, ProductUpdate, StockAdjustment
from ..services.product import ProductService


def product_router(service: ProductService):
    router = APIRouter(prefix="/products", tags=["products"])

    @router.get("/", status_code=status.HTTP_200_OK)
    async def list_products():
        response = await service.repository.get_active()
        return [rsp.__dict__ for rsp in response]

    @router.get(
        "/{product_id}", response_model=ProductRead, status_code=status.HTTP_200_OK
    )
    async def get_product(product_id: int):
        product = await service.repository.get_by_id(product_id)
        if not product:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, detail="Product not found"
            )
        return product

    @router.post("/", response_model=ProductRead, status_code=status.HTTP_201_CREATED)
    async def create_product(data: ProductCreate):
        response = await service.create_product(**data.model_dump())

        return ProductRead(**response.__dict__)

    @router.patch(
        "/{product_id}", response_model=ProductRead, status_code=status.HTTP_200_OK
    )
    async def update_product(product_id: int, data: ProductUpdate):
        product = await service.repository.get_by_id(product_id)
        if not product:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, detail="Product not found"
            )

        update_data = data.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(product, key, value)

        return await service.repository.save(product)

    @router.delete("/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
    async def delete_product(product_id: int):
        product = await service.repository.get_by_id(product_id)
        if not product:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, detail="Product not found"
            )
        await service.repository.delete(product)
        return None

    @router.post(
        "/{product_id}/adjust",
        response_model=ProductRead,
        status_code=status.HTTP_200_OK,
    )
    async def adjust_stock(product_id: int, data: StockAdjustment):
        try:
            return await service.adjust_stock(
                product_id=product_id,
                quantity=data.quantity,
                movement_type=MovementType(data.type),
                reason=data.reason,
            )
        except ValueError as e:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

    return router
