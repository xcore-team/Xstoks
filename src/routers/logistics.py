from fastapi import APIRouter, HTTPException, status
from ..services.logistics import LogisticsService
from ..schemas.location import LocationCreate, LocationRead, ShipmentCreate, ShipmentRead
from typing import List

def logistics_router(service: LogisticsService):
    router = APIRouter(prefix="/logistics", tags=["logistics"])

    # --- Locations ---
    @router.get("/locations", response_model=List[LocationRead], status_code=status.HTTP_200_OK)
    async def list_locations():
        from ..repositories.location import LocationRepository
        repo = LocationRepository(service.session)
        return await repo.get_all()

    @router.post("/locations", response_model=LocationRead, status_code=status.HTTP_201_CREATED)
    async def create_location(data: LocationCreate):
        from ..models.location import Location
        location = Location(**data.model_dump())
        service.session.add(location)
        await service.session.flush()
        return location

    # --- Transfers & Shipments ---
    @router.post("/transfers", response_model=ShipmentRead, status_code=status.HTTP_201_CREATED)
    async def create_transfer(data: ShipmentCreate):
        try:
            items_data = [item.model_dump() for item in data.items]
            return await service.create_transfer(
                source_id=data.source_id,
                dest_id=data.dest_id,
                items_data=items_data
            )
        except ValueError as e:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

    @router.get("/transfers/{shipment_id}", response_model=ShipmentRead, status_code=status.HTTP_200_OK)
    async def get_transfer(shipment_id: int):
        shipment = await service.shipment_repo.get_by_id(shipment_id)
        if not shipment:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Shipment not found")
        return shipment

    @router.post("/transfers/{shipment_id}/receive", response_model=ShipmentRead, status_code=status.HTTP_200_OK)
    async def confirm_delivery(shipment_id: int):
        try:
            return await service.confirm_delivery(shipment_id)
        except ValueError as e:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

    return router
