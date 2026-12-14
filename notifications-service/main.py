from fastapi import FastAPI
import aio_pika
import json

from contextlib import asynccontextmanager

from app.routers import router
from app.database import engine, async_session
from app.models import Base, Notification


async def callback_message(mess: aio_pika.abc.AbstractIncomingMessage):
    messg = json.loads(mess.body.decode())
    async with async_session() as session:
        new_notification = Notification(order_id=messg["order_id"], amount=messg["amount"], title="сообщение от оплате", text="оплата успешна!")
        session.add(new_notification)
        await session.commit()
    await mess.ack()


@asynccontextmanager
async def lifespan(app:FastAPI):
    async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)
    app.state.conn = await aio_pika.connect_robust("amqp://guest:guest@rabbitmq/")
    app.state.channel = await app.state.conn.channel()
    exchange = await app.state.channel.declare_exchange("payments_events", aio_pika.ExchangeType.FANOUT, durable=True)
    queue = await app.state.channel.declare_queue("notifications_payments_queue")
    await queue.bind(exchange)
    await queue.consume(callback_message)
    try:
        yield

    finally:
        await app.state.conn.close()


app = FastAPI(lifespan=lifespan)

app.include_router(router)