from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from app.config import setting



url = f"postgresql+asyncpg://{setting.POSTGRES_USER}:{setting.POSTGRES_PASSWORD}@{setting.POSTGRES_HOST}:{setting.PORT}/{setting.POSTGRES_DB}"

engine = create_async_engine(url)
async_session = async_sessionmaker(engine, expire_on_commit=False)

async def get_session():
    async with async_session() as session:
        yield session 