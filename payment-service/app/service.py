import json
from uuid import uuid4

from fastapi import Request
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.schemas import PaymentCreate, PaymentRead, Event
from app.models import PaymentORM 

from app.rebbit import public_event


class PaymentService:
    def __init__(self, db: AsyncSession):
        self.session = db

    async def get_list(self):
        result = await self.session.scalars(select(PaymentORM))
        return result.all()    

    async def get(self, payment_id: str):
        if (payment:= await self.session.get(PaymentORM, payment_id)) is not None:
            return payment

    async def create(self, payload: PaymentCreate):
        payment = PaymentORM(order_id=payload.order_id, status="created", amount = payload.amount)
        self.session.add(payment)
        await self.session.commit()
        return payment


    async def payment_floy(self, payload: PaymentCreate, payment: PaymentORM, request: Request,):
        payment.status = "saccsess"
        await self.session.commit()
        event = Event(event_id=str(lambda: uuid4()), order_id=payload.order_id, status="saccsess", amount=payload.amount)
        await public_event(request, event.model_dump())




    