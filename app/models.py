from sqlalchemy import Column, Integer, String, DateTime, Boolean
from sqlalchemy.types import Enum as SQLAlchemyEnum
from app.database import Base
from datetime import datetime, timezone
from enum import Enum

class Role(str, Enum):
    ADMIN = "admin"
    USER = "user"

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    is_active = Column(Boolean, default=True)
    role = Column(SQLAlchemyEnum(Role), default=Role.USER)
    created_at = Column(DateTime, default=datetime.now(timezone.utc))
    updated_at = Column(DateTime, default=datetime.now(timezone.utc))