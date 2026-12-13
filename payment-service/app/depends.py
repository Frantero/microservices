from fastapi import Depends
from app.database import get_session
from app.service import PaymentService
from sqlalchemy.ext.asyncio import AsyncSession

async def get_payment_service(db: AsyncSession = Depends(get_session)):
    return PaymentService(db)


