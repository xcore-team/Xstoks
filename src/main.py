from fastapi import APIRouter
from xcore.sdk import AutoDispatchMixin, TrustedBase

from .routers.analytics import analytics_router
from .routers.categories import category_router
from .routers.logistics import logistics_router
from .routers.orders import order_router
from .routers.products import product_router
from .routers.suppliers import supplier_router
from .services import (
    AnalyticsService,
    CategoryService,
    ForecastingService,
    LogisticsService,
    OrderService,
    ProductService,
    SupplierService,
)
from .tasks import check_inventory_alerts, update_all_forecasts


class Plugin(AutoDispatchMixin, TrustedBase):
    """
    XStock Plugin for inventory management.
    Compliant with xcore SDK specifications.
    """

    async def _initialize_tables(self, db):
        from .models import Base

        async with db.engine.begin() as engine:
            await engine.run_sync(Base.metadata.create_all)

    async def on_load(self) -> None:
        """
        Lifecycle method called when the plugin is loaded by the xcore kernel.
        """
        self.app = APIRouter()
        db = self.get_service("db")
        await self._initialize_tables(db=db)

        async with db.session() as session:
            # Initialize all services
            p_service = ProductService(session, self.ctx)
            s_service = SupplierService(session)
            c_service = CategoryService(session)
            o_service = OrderService(session)
            l_service = LogisticsService(session)
            a_service = AnalyticsService(session)
            f_service = ForecastingService(session)

            cache = self.get_service("cache")
            scheduler = self.get_service("scheduler")

            # 1. Register all routers under the /xstock prefix
            self.app.include_router(product_router(p_service))
            self.app.include_router(supplier_router(s_service))
            self.app.include_router(category_router(c_service))
            self.app.include_router(order_router(o_service))
            self.app.include_router(logistics_router(l_service))
            self.app.include_router(analytics_router(a_service, f_service, cache))

            # 2. Register Scheduled Tasks
            if scheduler:
                # Run demand forecast every day at midnight
                scheduler.add_job(
                    update_all_forecasts,
                    "cron",
                    hour=0,
                    minute=0,
                    args=[f_service, p_service],
                    job_id="daily_forecast",
                )
                # Check for low stock every hour
                scheduler.add_job(
                    check_inventory_alerts,
                    "interval",
                    hours=1,
                    args=[p_service, self.ctx],
                    job_id="inventory_check",
                )

        # 3. Dynamic Stock Reactions
        @self.ctx.events.on("order.created")
        async def _on_order_created(event):
            """Log order events for stock analysis."""
            logger.info(f"XStock: New order detected, pending stock deduction: {event.data}")

        @self.ctx.events.on("stock.low")
        async def _on_stock_low(event):
            """Proactive reaction when stock is low."""
            logger.warning(f"XStock: System-wide low stock alert for {event.data['name']}")
            # Here we could call an extension like ext.email to notify admins

    async def on_unload(self) -> None:
        """Cleanup when the plugin is disabled."""
        print("XStock Plugin is shutting down.")

    def get_router(self) -> "APIRouter | None":
        return self.app
