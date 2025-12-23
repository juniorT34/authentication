from pydantic import BaseModel, EmailStr
from datetime import datetime
from app.models import Role

class UserCreate(BaseModel):
    email: EmailStr
    password: str

class UserRead(BaseModel):
    id: int
    email: EmailStr
    is_active: bool
    role: Role
    created_at: datetime
    updated_at: datetime

class Token(BaseModel):
    access_token: str
    token_type: str = "Bearer"

class TokenData(BaseModel):
    user_id: int
    role: Role
    exp: datetime

class UserUpdate(BaseModel):
    email: EmailStr
    password: str
    is_active: bool
    role: Role
    updated_at: datetime

class UserDelete(BaseModel):
    id: int
    deleted_at: datetime

class UserOut(BaseModel):
    id: int
    email: EmailStr
    is_active: bool
    role: Role
    Token: Token
    created_at: datetime
    updated_at: datetime