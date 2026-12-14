from contextlib import asynccontextmanager
import aio_pika
from fastapi import FastAPI
import uvicorn
import asyncio
from app.router import router
from app.database import engine
from app.models import Base


# async def callback_message(message: aio_pika.abc.AbstractIncomingMessage):
#     print(message.body.decode(), flush=True)
#     await message.ack()

@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    app.state.connection = await aio_pika.connect_robust("amqp://guest:guest@rabbitmq/")
    app.state.channel = await app.state.connection.channel()
    app.state.exchange = await app.state.channel.declare_exchange("payments_events", aio_pika.ExchangeType.FANOUT, durable=True)
    try:
        yield
    finally:
        await app.state.connection.close()

app = FastAPI(lifespan=lifespan)

app.include_router(router)

if "__main__" == __name__:
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)


