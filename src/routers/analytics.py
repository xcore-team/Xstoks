from fastapi import APIRouter, Depends
from ..services import AnalyticsService, ForecastingService
from xcore.services.cache import CacheService
from ..schemas.analytics import ABCAnalysis, DemandForecast, AnalyticsSummary
from typing import Optional

def analytics_router(analytics_service: AnalyticsService, forecasting_service: ForecastingService, cache: CacheService):
    router = APIRouter(prefix="/analytics", tags=["analytics"])

    @router.get("/summary", response_model=AnalyticsSummary)
    async def get_summary():
        cached_summary = await cache.get("analytics_summary")
        if cached_summary:
            return cached_summary
            
        summary = {
            "status": "active",
            "metrics": ["abc_analysis", "demand_forecast"]
        }
        await cache.set("analytics_summary", summary, expire=3600)
        return summary

    @router.get("/abc", response_model=ABCAnalysis)
    async def get_abc_analysis():
        """Returns the ABC classification of products based on stock value."""
        return await analytics_service.get_abc_analysis()

    @router.get("/forecast/{product_id}", response_model=DemandForecast)
    async def get_demand_forecast(product_id: int, days: int = 30):
        """Returns the predicted demand for a specific product."""
        prediction = await forecasting_service.predict_demand(product_id, days_ahead=days)
        return {
            "product_id": product_id, 
            "forecasted_demand": prediction, 
            "period_days": days
        }

    return router
