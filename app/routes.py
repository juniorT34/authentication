from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import User
from app.schemas import UserCreate, UserRead
from passlib.context import CryptContext
from datetime import datetime, timezone

router = APIRouter()