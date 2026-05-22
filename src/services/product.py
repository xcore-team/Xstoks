from sqlalchemy.ext.asyncio import AsyncSession
from ..repositories.product import ProductRepository
from ..repositories.movement import StockMovementRepository
from ..models.product import Product
from ..models.movement import StockMovement
from ..models.enums import MovementType
from typing import Optional, Sequence, Any

class ProductService:
    def __init__(self, session: AsyncSession, ctx: Optional[Any] = None):
        self.session = session
        self.ctx = ctx
        self.repository = ProductRepository(session)
        self.movement_repo = StockMovementRepository(session)

    async def create_product(self, reference: str, name: str, purchase_price: float, sale_price: float, quantity_in_stock: int = 0, **kwargs) -> Product:
        product = Product(
            reference=reference, 
            name=name, 
            purchase_price=purchase_price, 
            sale_price=sale_price, 
            quantity_in_stock=quantity_in_stock,
            **kwargs
        )
        return await self.repository.save(product)

    async def adjust_stock(self, product_id: int, quantity: int, movement_type: MovementType, reason: str = None) -> Product:
        product = await self.repository.get_by_id(product_id)
        if not product:
            raise ValueError("Product not found")

        quantity_before = product.quantity_in_stock
        
        if movement_type in [MovementType.IN, MovementType.RETURN]:
            product.quantity_in_stock += quantity
        else:
            if product.quantity_in_stock < quantity:
                raise ValueError("Insufficient stock")
            product.quantity_in_stock -= quantity

        movement = StockMovement(
            product_id=product.id,
            type=movement_type,
            quantity=quantity,
            quantity_before=quantity_before,
            quantity_after=product.quantity_in_stock,
            reason=reason
        )
        
        self.session.add(movement)
        await self.repository.save(product)

        # Émettre l'événement pour xflows
        if self.ctx and hasattr(self.ctx, "events"):
            import logging
            l = logging.getLogger("xstock.debug")
            l.info("ÉMISSION EVENT stock.updated pour %s (qty=%d)", product.name, product.quantity_in_stock)
            await self.ctx.events.emit("stock.updated", {
                "product_id": product.id,
                "name": product.name,
                "quantity_before": quantity_before,
                "quantity_after": product.quantity_in_stock,
                "safety_stock": product.alert_threshold if hasattr(product, "alert_threshold") else 10
            })

        return product

    async def get_low_stock(self) -> Sequence[Product]:
        return await self.repository.get_low_stock()
