from pwdlib import PasswordHash
from app.database.models import User
import jwt
from datetime import datetime, timedelta, timezone
from app.core.config import settings


SECRET_KEY = settings.JWT_SECRET_KEY
ALGORITHM= "HS256"

password_hash = PasswordHash.recommended()

#Hash a password:
def hash_password(password:str) -> str:
    return password_hash.hash(password)

#Verify a password
def verify_password(plain_password : str, hashed_password: str) -> bool:
    return password_hash.verify(plain_password, hashed_password)

def jwt_token_generation(user:User):
    payload = {
        "sub":str(user.id),
        "role":str(user.role),
        "exp":datetime.now(timezone.utc) + timedelta(minutes=30)
    }
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)




