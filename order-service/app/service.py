from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import Order, OrderItem
from app.schemas import OrderCreateSchema, OrderReadShema, PaymentCreate, OrderItemReadSchema
from app.client.client_catalog import ClientCatalog
from app.client.client_playment import ClientPlayment


class OrderService:
    def __init__(self, db: AsyncSession, client_catalog: ClientCatalog, client_payment: ClientPlayment):
        self.session = db
        self.client_catalog = client_catalog
        self.clinet_payment = client_payment

    async def get_all(self):
        result = await self.session.scalars(select(Order))
        return result.all()


    async def get(self, order_id: str):
        if (order:= await self.session.get(Order, order_id) is not None):
            return order
        else:
            raise "NotFound"

    async def create(self, payload: OrderCreateSchema):
        products = []
        for item in payload.items:
            product = await self.client_catalog.get_product(item.product_id)
            products.append({
                "product_id": product["id"],
                "product_name": product["name"],
                "quantity": item.quantity,
                "unit_price": product["price"],
            })
        total_amount = sum([i["unit_price"] * i["quantity"] for i in products])
        items = [OrderItem(**item_data) for item_data in products]
        order = Order(
            user_id=payload.user_id,
            status="created",
            total_amount=total_amount,
            items=items,
        )
        self.session.add(order)
        await self.session.commit()
        await self.session.refresh(order, attribute_names=["items"])

        await self.clinet_payment.create_payment(PaymentCreate(order_id=order.id, user_id=order.user_id, amount=total_amount))
        
        # return OrderReadShema(
        #     id=order.id, 
        #     user_id=order.user_id, 
        #     status = "created", 
        #     total_amount=total_amount, 
        #     items=[OrderItemReadSchema(product_id=i.product_id, product_name=i.product_name, quantity=i.quantity,nit_price=i.unit_price) for i in items]
            
        # )
        return {"status": "ok"}