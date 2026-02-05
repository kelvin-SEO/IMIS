# app/api/users.py
from fastapi import APIRouter, Depends, HTTPException, status 
from pydantic import BaseModel 
from sqlalchemy.orm import Session 
from app.db.session import get_db
from app.db import models
from app.core.security import hash_password

router = APIRouter() 

class UserCreate(BaseModel): 
    username: str
    password: str
    role: str = "analyst"  # Default role

@router.post("/create", status_code=201) 
def create_user(user: UserCreate, db: Session = Depends(get_db)) -> dict[str, int | str]: 
    existing = db.query(models.User).filter(models.User.username == user.username).first() 
    if existing:
        raise HTTPException(status_code=400, detail="Username already exists")
    
    db_user = models.User(
        username=user.username,
        hashed_password=hash_password(user.password),
        role=user.role
    )
    db.add(db_user) 
    db.commit() 
    db.refresh(db_user) 
    return {"id": db_user.id, "username": db_user.username, "role": db_user.role}
