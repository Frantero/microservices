import datetime

from pwdlib import PasswordHash
import jwt
from app.models import User

password_hash = PasswordHash.recommended()

async def hash_passwd(password: str):
    return password_hash.hash(password)


async def verify_password(password: str, encode_password: str):
    return password_hash.verify(password, hash=encode_password)


async def access_token(user: User):
    now = datetime.now(datetime.UTC)
    expires_in = now + datetime.timedelta(seconds=3600)
    payload = {
        "user_id": user.id,
        "email": user.email,
        "role": "user",
        "exp": expires_in
    }

    token = jwt.encode(
        payload,
        key="7c1aaba1acb46bc4067cfa5f8eec48a21f9ab04bc540244602720a75e9716586",
        algorithm="HS256"
    )
    return token




