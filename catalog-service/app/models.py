from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy.ext.asyncio import AsyncAttrs

from uuid import uuid4

class Base(DeclarativeBase, AsyncAttrs):
    id: Mapped[str] = mapped_column(primary_key=True, default=lambda: str(uuid4()))


class Product(Base):
    __tablename__ = "product"

    name: Mapped[str] 
    description: Mapped[str] 
    price: Mapped[int] 
    image: Mapped[str] 
    category: Mapped[str]