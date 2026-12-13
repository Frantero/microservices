from pydantic import BaseModel

class OrderItemCreateSchema(BaseModel):
    product_id: str
    quantity: int


class OrderCreateSchema(BaseModel):
    user_id: str
    items: list[OrderItemCreateSchema]

class OrderItemReadSchema(BaseModel):
    product_id: str
    product_name: str
    quantity: int
    unit_price: int

class OrderReadShema(BaseModel):
    id: str
    user_id: str
    status: str
    total_amount: int
    items: list[OrderItemReadSchema]


class PaymentCreate(BaseModel):
    order_id: str
    user_id: str
    amount: int


