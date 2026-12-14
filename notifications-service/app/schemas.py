from pydantic import BaseModel

class Notification(BaseModel):
    id: str
    order_id: str
    amount: int
    title: str
    text: str
