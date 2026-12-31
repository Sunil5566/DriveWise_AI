from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.database.models import User
from app.schemas.user import UserCreate, UserResponse
from app.services.user_service import create_user
from app.core.dependencies import require_role


router = APIRouter(
    prefix="/admin",
    tags=["Admin"]
)


@router.post("/users", response_model=UserResponse, status_code=201)
def create_new_user(
    user_data: UserCreate,
    current_user: User = Depends(require_role(["admin"])),
    db: Session = Depends(get_db)
):
    try:
        new_user = create_user(db, user_data)
        return new_user

    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )