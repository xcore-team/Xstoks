from typing import List

from fastapi import APIRouter, HTTPException, status

from ..schemas.supplier import SupplierCreate, SupplierRead, SupplierUpdate
from ..services.supplier import SupplierService


def supplier_router(service: SupplierService):
    router = APIRouter(prefix="/suppliers", tags=["suppliers"])

    @router.get("/", response_model=List[SupplierRead], status_code=status.HTTP_200_OK)
    async def list_suppliers():
        return await service.repository.get_all()

    @router.post("/", response_model=SupplierRead, status_code=status.HTTP_201_CREATED)
    async def create_supplier(data: SupplierCreate):
        return await service.register_supplier(data=data.model_dump())

    @router.patch(
        "/{supplier_id}", response_model=SupplierRead, status_code=status.HTTP_200_OK
    )
    async def update_supplier(supplier_id: int, data: SupplierUpdate):
        supplier = await service.repository.get_by_id(supplier_id)
        if not supplier:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, detail="Supplier not found"
            )

        update_data = data.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(supplier, key, value)

        return await service.repository.save(supplier)

    @router.delete("/{supplier_id}", status_code=status.HTTP_204_NO_CONTENT)
    async def delete_supplier(supplier_id: int):
        supplier = await service.repository.get_by_id(supplier_id)
        if not supplier:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, detail="Supplier not found"
            )
        await service.repository.delete(supplier)
        return None

    return router
