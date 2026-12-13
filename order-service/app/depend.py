from fastapi import Depends
from app.database import get_session
from sqlalchemy.ext.asyncio import AsyncSession
from app.service import OrderService
from app.client.client_catalog import ClientCatalog
from app.client.client_playment import ClientPlayment

async def get_catalog_client():
    return ClientCatalog("http://127.0.0.1:8000")

async def get_payment_service():
    return ClientPlayment("http://127.0.0.1:8002")


async def get_order_service(
        db: AsyncSession = Depends(get_session), 
        catalog_client: ClientCatalog = Depends(get_catalog_client),
        payment_client: ClientPlayment = Depends(get_payment_service)
):
    return OrderService(db, catalog_client, payment_client)