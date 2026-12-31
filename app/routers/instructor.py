from fastapi import APIRouter, Depends

from app.database.models import User
from app.core.dependencies import require_role


router = APIRouter(
    prefix="/instructor",
    tags=["Instructor"]
)


@router.get("/profile")
def instructor_profile(
    current_user: User = Depends(
        require_role(["admin", "instructor"])
    )
):
    return {
        "message": "Welcome to instructor dashboard",
        "user_id": current_user.id,
        "full_name": current_user.full_name,
        "role": current_user.role
    }