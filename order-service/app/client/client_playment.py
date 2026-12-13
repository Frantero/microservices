import httpx
from app.schemas import PaymentCreate

class ClientPlayment:
    def __init__(self, base_url: str):
        self.base_url = base_url

    async def create_payment(self, pay: PaymentCreate):

        respons = httpx.post(f"{self.base_url}/payments", json=pay.model_dump())
        return respons.json()
