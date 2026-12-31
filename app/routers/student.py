from fastapi import APIRouter, Depends

from app.database.models import User
from app.core.dependencies import require_role


router = APIRouter(
    prefix="/student",
    tags=["Student"]
)


@router.get("/profile")
def student_profile(
    current_user: User = Depends(
        require_role(["admin", "student"])
    )
):
    return {
        "message": "Welcome to student dashboard",
        "user_id": current_user.id,
        "full_name": current_user.full_name,
        "role": current_user.role
    }