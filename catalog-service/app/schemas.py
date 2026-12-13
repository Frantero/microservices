from pydantic import BaseModel

class Product(BaseModel):
    id: str
    name: str
    description: str
    price: int
    image: str
    category: str