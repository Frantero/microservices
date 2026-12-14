from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy.ext.asyncio import AsyncAttrs

from uuid import uuid4

class Base(DeclarativeBase, AsyncAttrs):
    id: Mapped[str] = mapped_column(primary_key=True, default=lambda: str(uuid4()))


class User(Base):
    __tablename__ = "users"

    email: Mapped[str] = mapped_column(unique=True)
    password_hash: Mapped[str]