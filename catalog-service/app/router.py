from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession


from app.schemas import Product as Product_shema
from app.models import Product
from app.database import get_session

router = APIRouter(prefix="/category")

@router.get("")
async def get_products(db: AsyncSession = Depends(get_session)) -> list[Product_shema]:
    result = await db.scalars(select(Product))
    return result.all()

@router.post("")
async def create_product(payload: Product_shema, db: AsyncSession = Depends(get_session)) -> Product_shema:
    new_product = Product(
        name = payload.name, 
        description = payload.description, 
        price = payload.price, 
        image = payload.image,
        category = payload.category
        )
    db.add(new_product)
    await db.commit()
    return Product_shema(
         id=new_product.id, 
         name=new_product.name, 
         description=new_product.description, 
         price=new_product.price, 
         image=new_product.image, 
         category=new_product.category
        )

@router.get("/{product_id}") 
async def get_product(product_id: str,  db: AsyncSession = Depends(get_session)) -> Product_shema:
      return await db.get(Product, product_id)




