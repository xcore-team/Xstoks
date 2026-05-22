from sqlalchemy import ForeignKey, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .base import Base

class InventoryLevel(Base):
    """Stock level of a product at a specific location."""
    __tablename__ = "inventory_levels"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    product_id: Mapped[int] = mapped_column(ForeignKey("products.id"))
    location_id: Mapped[int] = mapped_column(ForeignKey("locations.id"))
    
    quantity: Mapped[int] = mapped_column(default=0)
    safety_stock: Mapped[int] = mapped_column(default=5) # Stock de sécurité
    min_level: Mapped[int] = mapped_column(default=10)   # Point de commande

    __table_args__ = (
        UniqueConstraint("product_id", "location_id", name="uq_product_location"),
    )

    # Relations
    product: Mapped["Product"] = relationship("Product", back_populates="inventory_levels")
    location: Mapped["Location"] = relationship("Location", back_populates="inventory_levels")
