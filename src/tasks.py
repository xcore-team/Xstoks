# src/tasks.py
from __future__ import annotations
from typing import TYPE_CHECKING
import logging

if TYPE_CHECKING:
    from .services.forecasting import ForecastingService
    from .services.product import ProductService
    from xcore import Xcore

logger = logging.getLogger("xstock.tasks")

async def update_all_forecasts(forecasting_service: ForecastingService, product_service: ProductService):
    """Recalculate forecasts for all active products."""
    logger.info("Task: Updating all demand forecasts...")
    products = await product_service.repository.get_all() # Changed from get_active to get_all if get_active missing
    for product in products:
        prediction = await forecasting_service.predict_demand(product.id, days_ahead=30)
        # Store or log the result
        logger.debug(f"Forecast for {product.name}: {prediction} units next 30 days")

async def check_inventory_alerts(product_service: ProductService, ctx: Xcore | None = None):
    """Check for low stock and emit events/log alerts."""
    logger.info("Task: Checking inventory levels...")
    low_stock_items = await product_service.get_low_stock()
    
    for item in low_stock_items:
        logger.warning(f"ALERT: Low stock for {item.name} ({item.reference}). Current: {item.quantity_in_stock}")
        
        # Emit a specific stock.low event for XMind or XFlow
        if ctx and hasattr(ctx, "events"):
            await ctx.events.emit("stock.low", {
                "product_id": item.id,
                "name": item.name,
                "reference": item.reference,
                "quantity": item.quantity_in_stock,
                "threshold": getattr(item, "alert_threshold", 0)
            })
