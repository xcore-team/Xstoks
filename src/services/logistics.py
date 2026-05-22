from sqlalchemy.ext.asyncio import AsyncSession
from ..repositories.shipment import ShipmentRepository
from ..repositories.inventory_level import InventoryLevelRepository
from ..models.shipment import Shipment, ShipmentItem
from ..models.enums import ShipmentStatus, MovementType
from ..models.movement import StockMovement
from datetime import datetime
from typing import List, Dict

class LogisticsService:
    def __init__(self, session: AsyncSession):
        self.session = session
        self.shipment_repo = ShipmentRepository(session)
        self.inventory_repo = InventoryLevelRepository(session)

    async def create_transfer(self, source_id: int, dest_id: int, items_data: List[Dict]) -> Shipment:
        """Create a shipment and deduct stock from source."""
        shipment_number = await self.shipment_repo.next_shipment_number()
        shipment = Shipment(
            shipment_number=shipment_number,
            source_location_id=source_id,
            destination_location_id=dest_id,
            status=ShipmentStatus.PREPARING
        )

        for item in items_data:
            product_id = item['product_id']
            qty = item['quantity']
            
            # Check source stock
            source_stock = await self.inventory_repo.get_by_product_and_location(product_id, source_id)
            if not source_stock or source_stock.quantity < qty:
                raise ValueError(f"Insufficient stock for product {product_id} at source location")

            # Create shipment item
            shipment_item = ShipmentItem(product_id=product_id, quantity=qty)
            shipment.items.append(shipment_item)

            # Deduct from source
            source_stock.quantity -= qty
            
            # Record movement
            movement = StockMovement(
                product_id=product_id,
                type=MovementType.TRANSFER,
                quantity=qty,
                quantity_before=source_stock.quantity + qty,
                quantity_after=source_stock.quantity,
                reason=f"Transfer to shipment {shipment_number}"
            )
            self.session.add(movement)

        return await self.shipment_repo.save(shipment)

    async def confirm_delivery(self, shipment_id: int) -> Shipment:
        """Mark shipment as delivered and add stock to destination."""
        shipment = await self.shipment_repo.get_by_id(shipment_id)
        if not shipment or shipment.status == ShipmentStatus.DELIVERED:
            raise ValueError("Invalid shipment or already delivered")

        for item in shipment.items:
            dest_stock = await self.inventory_repo.get_by_product_and_location(
                item.product_id, shipment.destination_location_id
            )
            
            if not dest_stock:
                # Initialize stock level if it doesn't exist
                from ..models.inventory_level import InventoryLevel
                dest_stock = InventoryLevel(
                    product_id=item.product_id,
                    location_id=shipment.destination_location_id,
                    quantity=0
                )
                self.session.add(dest_stock)

            qty_before = dest_stock.quantity
            dest_stock.quantity += item.quantity
            
            # Record movement
            movement = StockMovement(
                product_id=item.product_id,
                type=MovementType.TRANSFER,
                quantity=item.quantity,
                quantity_before=qty_before,
                quantity_after=dest_stock.quantity,
                reason=f"Received from shipment {shipment.shipment_number}"
            )
            self.session.add(movement)

        shipment.status = ShipmentStatus.DELIVERED
        shipment.actual_arrival_date = datetime.utcnow()
        return await self.shipment_repo.save(shipment)
