from sqlalchemy.ext.asyncio import AsyncSession
from ..repositories.order import OrderRepository
from ..models.order import Order, OrderItem
from ..models.enums import OrderStatus, MovementType
from .product import ProductService
from typing import List, Dict

class OrderService:
    def __init__(self, session: AsyncSession):
        self.session = session
        self.repository = OrderRepository(session)
        self.product_service = ProductService(session)

    async def create_order(self, supplier_id: int, items_data: List[Dict]) -> Order:
        order_number = await self.repository.next_order_number()
        order = Order(order_number=order_number, supplier_id=supplier_id)
        
        for item in items_data:
            order_item = OrderItem(
                product_id=item['product_id'],
                quantity=item['quantity'],
                unit_price=item['unit_price']
            )
            order.items.append(order_item)
            
        return await self.repository.save(order)

    async def receive_order(self, order_id: int) -> Order:
        order = await self.repository.get_by_id(order_id)
        if not order or order.status != OrderStatus.PENDING:
            raise ValueError("Invalid order or already processed")

        for item in order.items:
            await self.product_service.adjust_stock(
                product_id=item.product_id,
                quantity=item.quantity,
                movement_type=MovementType.IN,
                reason=f"Order reception {order.order_number}"
            )

        order.status = OrderStatus.RECEIVED
        order.received_date = datetime.utcnow()
        return await self.repository.save(order)
