from pydantic import BaseModel

class PaymentCreate(BaseModel):
    order_id: str
    amount: int


class PaymentRead(BaseModel):
    id: str
    order_id: str
    amount: int


class Event(BaseModel):
    event_id: str
    order_id: str
    status: str
    amount: int
