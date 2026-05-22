from datetime import datetime
from decimal import Decimal
from typing import List, Optional
from sqlalchemy import String, Text, Numeric, Boolean, DateTime, ForeignKey, CheckConstraint, Index
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .base import Base

class Product(Base):
    """Stock product."""
    __tablename__ = "products"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    reference: Mapped[str] = mapped_column(String(50), unique=True)
    name: Mapped[str] = mapped_column(String(200))
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    purchase_price: Mapped[Decimal] = mapped_column(Numeric(10, 2), default=0)
    sale_price: Mapped[Decimal] = mapped_column(Numeric(10, 2), default=0)
    quantity_in_stock: Mapped[int] = mapped_column(default=0)
    
    alert_threshold: Mapped[int] = mapped_column(default=10)
    unit: Mapped[str] = mapped_column(String(20), default="unit")
    
    category_id: Mapped[Optional[int]] = mapped_column(ForeignKey("categories.id"))
    supplier_id: Mapped[Optional[int]] = mapped_column(ForeignKey("suppliers.id"))
    
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    __table_args__ = (
        CheckConstraint("purchase_price >= 0", name="ck_product_purchase_price_positive"),
        CheckConstraint("sale_price >= 0", name="ck_product_sale_price_positive"),
        Index("ix_product_reference", "reference"),
    )

    # Relations
    category: Mapped[Optional["Category"]] = relationship("Category", back_populates="products")
    supplier: Mapped[Optional["Supplier"]] = relationship("Supplier", back_populates="products")
    movements: Mapped[List["StockMovement"]] = relationship("StockMovement", back_populates="product")
    order_items: Mapped[List["OrderItem"]] = relationship("OrderItem", back_populates="product")
    inventory_levels: Mapped[List["InventoryLevel"]] = relationship("InventoryLevel", back_populates="product")

    @property
    def total_quantity(self) -> int:
        return sum(level.quantity for level in self.inventory_levels)

    @property
    def is_out_of_stock(self) -> bool:
        return self.total_quantity == 0

    def __repr__(self) -> str:
        return f"<Product id={self.id} ref='{self.reference}' stock={self.total_quantity}>"
