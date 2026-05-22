from sqlalchemy.ext.asyncio import AsyncSession
from ..repositories.product import ProductRepository
from typing import List, Dict, Any

class AnalyticsService:
    def __init__(self, session: AsyncSession):
        self.product_repo = ProductRepository(session)

    async def get_abc_analysis(self) -> Dict[str, List[Dict[str, Any]]]:
        products = await self.product_repo.get_active()
        
        if not products:
            return {"A": [], "B": [], "C": []}

        # Calculate total value for each product
        data = []
        total_inventory_value = 0
        for p in products:
            val = float(p.quantity_in_stock * p.purchase_price)
            data.append({
                "id": p.id,
                "name": p.name,
                "reference": p.reference,
                "value": val
            })
            total_inventory_value += val

        # Sort by value descending
        data.sort(key=lambda x: x["value"], reverse=True)

        # Categorize
        abc_data = {"A": [], "B": [], "C": []}
        cumulative_value = 0
        
        for item in data:
            cumulative_value += item["value"]
            percentage = (cumulative_value / total_inventory_value * 100) if total_inventory_value > 0 else 100
            
            if percentage <= 70:
                item["category"] = "A"
                abc_data["A"].append(item)
            elif percentage <= 90:
                item["category"] = "B"
                abc_data["B"].append(item)
            else:
                item["category"] = "C"
                abc_data["C"].append(item)
                
        return abc_data
