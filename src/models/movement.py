from datetime import datetime
from typing import Optional
from sqlalchemy import String, DateTime, ForeignKey, Enum, CheckConstraint, Index
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .base import Base
from .enums import MovementType

class StockMovement(Base):
    """Stock movement history."""
    __tablename__ = "stock_movements"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    product_id: Mapped[int] = mapped_column(ForeignKey("products.id"))
    type: Mapped[MovementType] = mapped_column(Enum(MovementType))
    quantity: Mapped[int] = mapped_column()
    quantity_before: Mapped[int] = mapped_column()
    quantity_after: Mapped[int] = mapped_column()
    reason: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    reference_doc: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    __table_args__ = (
        CheckConstraint("quantity > 0", name="ck_movement_quantity_positive"),
        Index("ix_movement_product", "product_id"),
    )

    # Relations
    product: Mapped["Product"] = relationship("Product", back_populates="movements")

    def __repr__(self) -> str:
        return f"<StockMovement id={self.id} type={self.type.value} qty={self.quantity}>"
