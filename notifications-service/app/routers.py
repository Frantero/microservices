from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_session
from app.models import Notification


router = APIRouter(prefix="/notification")

@router.get("")
async def get_all_notifications(db: AsyncSession = Depends(get_session)):
    result = await db.scalars(select(Notification))
    return result.all()


@router.get("/{notifications_id}")
async def get_notification(notifications_id: str, db: AsyncSession = Depends(get_session)):
    return await db.get(Notification, notifications_id)


