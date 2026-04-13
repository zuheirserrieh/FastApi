from enum import Enum
from typing import Optional

from pydantic import BaseModel, ConfigDict, EmailStr, Field, field_validator


PHONE_PATTERN = r"^\+?[1-9]\d{7,14}$"


class UserType(str, Enum):
    admin = "admin"
    client = "client"


class UserBase(BaseModel):
    first_name: str = Field(..., min_length=1, max_length=100)
    last_name: str = Field(..., min_length=1, max_length=100)
    email: EmailStr
    phone_number: str = Field(..., pattern=PHONE_PATTERN)
    city: str = Field(..., min_length=1, max_length=100)
    age: int = Field(..., gt=0)
    user_type: UserType

    @field_validator("first_name", "last_name", "city")
    @classmethod
    def strip_and_validate_text(cls, value: str) -> str:
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("Field must not be empty")
        return cleaned


class UserCreate(UserBase):
    password: str = Field(..., min_length=8, max_length=128)


class UserUpdate(BaseModel):
    first_name: Optional[str] = Field(None, min_length=1, max_length=100)
    last_name: Optional[str] = Field(None, min_length=1, max_length=100)
    email: Optional[EmailStr] = None
    phone_number: Optional[str] = Field(None, pattern=PHONE_PATTERN)
    city: Optional[str] = Field(None, min_length=1, max_length=100)
    age: Optional[int] = Field(None, gt=0)
    user_type: Optional[UserType] = None
    password: Optional[str] = Field(None, min_length=8, max_length=128)

    @field_validator("first_name", "last_name", "city")
    @classmethod
    def strip_optional_text(cls, value: Optional[str]) -> Optional[str]:
        if value is None:
            return value
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("Field must not be empty")
        return cleaned


class UserResponse(UserBase):
    id: int

    model_config = ConfigDict(from_attributes=True)


class LoginRequest(BaseModel):
    email: EmailStr
    password: str = Field(..., min_length=1)


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


class UserListResponse(BaseModel):
    total: int
    page: int
    page_size: int
    users: list[UserResponse]


class CountResponse(BaseModel):
    total_users: int


class AverageAgeResponse(BaseModel):
    average_age: float


class CityStat(BaseModel):
    city: str
    users_count: int


class TopCitiesResponse(BaseModel):
    top_cities: list[CityStat]
