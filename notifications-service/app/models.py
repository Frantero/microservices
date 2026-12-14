from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy.ext.asyncio import AsyncAttrs

from uuid import uuid4

class Base(DeclarativeBase, AsyncAttrs):
    id: Mapped[str] = mapped_column(primary_key=True, default=lambda: str(uuid4()))


class Notification(Base):
    __tablename__ = "notifications"

    order_id: Mapped[str]
    amount: Mapped[int]
    title: Mapped[str]
    text: Mapped[str]