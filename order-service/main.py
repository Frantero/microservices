from contextlib import asynccontextmanager
import json
import aio_pika
from fastapi import FastAPI
import uvicorn

from app.routers import router
from app.models import Base, Order
from app.database import engine
from app.database import async_session

async def callback_message(message: aio_pika.abc.AbstractIncomingMessage):
    messg = json.loads(message.body.decode())
    async with async_session() as session:
        order = await session.get(Order, messg["order_id"])
        order.status = "paid"
        await session.commit()
        print("Оплата успешна")

    await message.ack()

@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    app.state.connection = await aio_pika.connect_robust(
        "amqp://guest:guest@rabbitmq/",
    )
    app.state.channel = await app.state.connection.channel()
    exchange = await app.state.channel.declare_exchange("payments_events", aio_pika.ExchangeType.FANOUT, durable=True)
    queue = await app.state.channel.declare_queue("order_payments_queue")
    await queue.bind(exchange)
    await queue.consume(callback_message)
    try:
        yield
    finally:
        await app.state.connection.close()


app = FastAPI(lifespan=lifespan)

app.include_router(router)


if __name__ == "__main__":
    uvicorn.run("main:app")