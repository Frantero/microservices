from sqlalchemy import ForeignKey
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
from sqlalchemy.ext.asyncio import AsyncAttrs

from uuid import uuid4

class Base(DeclarativeBase, AsyncAttrs):
    id: Mapped[str] = mapped_column(primary_key=True, default=lambda: str(uuid4()))

class OrderItem(Base):
    __tablename__ = "order_irems"

    order_id: Mapped[str] = mapped_column(ForeignKey("orders.id"))
    product_id: Mapped[str]
    product_name: Mapped[str]
    quantity: Mapped[int]
    unit_price: Mapped[int]
    order: Mapped[Order] = relationship("Order", back_populates="items")

class Order(Base):
    __tablename__ = "orders"

    user_id: Mapped[str]
    status: Mapped[str] = mapped_column(default="created")
    total_amount: Mapped[int]
    items: Mapped[list[OrderItem]] = relationship("OrderItem", back_populates="order", lazy="selectin")

    