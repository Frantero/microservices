import json

from fastapi import Request
import aio_pika

async def public_event(req: Request, message: dict):
    await req.app.state.exchange.publish(
        aio_pika.Message(body=json.dumps(message).encode()),
        routing_key="",
    )
    return {"status": "ok"}