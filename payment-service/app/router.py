from fastapi import APIRouter, Depends, Request
from app.depends import get_payment_service
from app.service import PaymentService


from app.schemas import PaymentCreate, PaymentRead


router = APIRouter(prefix="/payments")

@router.get("")
async def get_patments(payment_service: PaymentService = Depends(get_payment_service)):
    return await payment_service.get_list()



@router.get("/{payment_id}") 
async def get_payment(payment_id: str, payment_service: PaymentService = Depends(get_payment_service)) -> PaymentRead:
    return await payment_service.get(payment_id)


@router.post("")
async def create_payment(payload: PaymentCreate, req: Request, payment_service: PaymentService = Depends(get_payment_service)) -> None:
    payment = await payment_service.create(payload)
    await payment_service.payment_floy(payload, payment, req)
    return {"status" : "ok"}

