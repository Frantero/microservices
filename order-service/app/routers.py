from fastapi import APIRouter, Depends
from app.depend import get_order_service
from app.service import OrderService
from app.schemas import OrderCreateSchema

router = APIRouter(prefix="/order")


@router.get("")
async def get_all_list(order_service: OrderService = Depends(get_order_service)):
    return await order_service.get_all()


@router.get("/{order_id}")
async def get_order(order_id: str, order_service: OrderService = Depends(get_order_service)):
    return await order_service.get(order_id)

@router.post("")
async def create_order(payload: OrderCreateSchema, order_service: OrderService = Depends(get_order_service)):
    return await order_service.create(payload)