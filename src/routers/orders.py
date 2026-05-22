from fastapi import APIRouter, HTTPException, status
from ..services.order import OrderService
from ..schemas.order import OrderCreate, OrderRead
from typing import List

def order_router(service: OrderService):
    router = APIRouter(prefix="/orders", tags=["orders"])

    @router.post("/", response_model=OrderRead, status_code=status.HTTP_201_CREATED)
    async def create_order(data: OrderCreate):
        # We need to convert pydantic items to dicts for the service
        items_data = [item.model_dump() for item in data.items]
        return await service.create_order(data.supplier_id, items_data)

    @router.post("/{order_id}/receive", response_model=OrderRead, status_code=status.HTTP_200_OK)
    async def receive_order(order_id: int):
        try:
            return await service.receive_order(order_id)
        except ValueError as e:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

    return router
