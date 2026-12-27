from sqlalchemy.orm import Session
from sqlalchemy import select

from app.database.models import User
from app.schemas.user import UserCreate
from app.core.security import  hash_password

def create_user(db:Session, user_data : UserCreate):
    #Check whether email already exist or not
    existing_user = db.scalar(
        select(User).where(User.email == user_data.email)
    )
    if existing_user:
        raise ValueError("Email already registered.")

    hashed_password = hash_password(user_data.password)

    new_user = User(
        full_name = user_data.full_name,
        email = user_data.email,
        hashed_password = hashed_password,
        role = user_data.role.value
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user