from sqlalchemy.ext.asyncio import AsyncSession
from ..repositories.movement import StockMovementRepository
from ..models.enums import MovementType
from datetime import datetime, timedelta
from typing import Dict, List
import statistics

class ForecastingService:
    def __init__(self, session: AsyncSession):
        self.movement_repo = StockMovementRepository(session)

    async def predict_demand(self, product_id: int, days_ahead: int = 30) -> float:
        """
        Predict future demand using Simple Exponential Smoothing on past sales (OUT movements).
        """
        # Get last 90 days of sales
        start_date = datetime.utcnow() - timedelta(days=90)
        movements = await self.movement_repo.get_by_period(
            start_date=start_date,
            end_date=datetime.utcnow(),
            product_id=product_id
        )
        
        # Filter only OUT movements and aggregate by day
        sales_by_day: Dict[str, int] = {}
        for m in movements:
            if m.type == MovementType.OUT:
                day = m.created_at.strftime("%Y-%m-%d")
                sales_by_day[day] = sales_by_day.get(day, 0) + m.quantity

        if not sales_by_day:
            return 0.0

        # Simple Exponential Smoothing (alpha = 0.3)
        values = list(sales_by_day.values())
        alpha = 0.3
        forecast = values[0]
        for i in range(1, len(values)):
            forecast = alpha * values[i] + (1 - alpha) * forecast
            
        return round(forecast * days_ahead, 2)

    def calculate_safety_stock(self, daily_demand_std_dev: float, lead_time_days: int, service_level_factor: float = 1.65) -> int:
        """
        Calculate safety stock using the formula: Z * std_dev * sqrt(lead_time)
        Default service level 95% (Z = 1.65).
        """
        import math
        return math.ceil(service_level_factor * daily_demand_std_dev * math.sqrt(lead_time_days))
