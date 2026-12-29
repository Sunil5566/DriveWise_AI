from enum import Enum
from pydantic import EmailStr, BaseModel, Field


# All available user roles
class UserRole(str, Enum):
    ADMIN = "admin"
    INSTRUCTOR = "instructor"
    STUDENT = "student"


# Roles allowed during account creation
class CreatableUserRole(str, Enum):
    INSTRUCTOR = "instructor"
    STUDENT = "student"


class UserCreate(BaseModel):
    full_name: str = Field(min_length=2, max_length=50)
    email: EmailStr
    password: str = Field(min_length=8)
    role: CreatableUserRole


class UserResponse(BaseModel):
    id: int
    full_name: str
    email: EmailStr
    role: UserRole
    is_active: bool

    model_config = {"from_attributes": True}

class UserLogin(BaseModel):
    email:EmailStr
    password:str
