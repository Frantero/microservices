from fastapi import APIRouter, Depends

from app.models import User
from app.schema import TokenResponse, UserLogin, UserRead, UserRegister
from app.security import hash_passwd, verify_password, access_token

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_session


router = APIRouter(prefix="/auth")

@router.post("/register")
async def register(payload: UserRegister, db: AsyncSession = Depends(get_session)) -> TokenResponse:
    user = User(email=payload.email, password_hash=await hash_passwd(payload.password))
    db.add(user)
    await db.commit()
    token = await access_token(user)
    return TokenResponse(access_token=token, user=UserRead(id=user.id, email=user.email))


@router.post("/login")
async def login(payload: UserLogin, db: AsyncSession = Depends(get_session)) -> TokenResponse:
    user = db.scalar(select(User).where(User.email == str(payload.email)))
    if not await verify_password(payload.password, user.password_hash):
        print("не верный пороль")
        return
    token = await access_token(user)
    return TokenResponse(access_token=token, user=UserRead(id=user.id, email=user.email))
    
    
    