# app/api/auth.py
from fastapi import APIRouter, Depends, HTTPException, status 
from sqlalchemy.orm import Session 
from pydantic import BaseModel 
from app.db.session import get_db
from app.db import models
from app.core.security import create_access_token, hash_password, verify_password


router = APIRouter() 

class AuthRequest(BaseModel): 
    username: str
    password: str

@router.post("/login") 
def login(auth: AuthRequest, db: Session = Depends(get_db)): 
    user = db.query(models.User).filter(models.User.username == auth.username).first() 
    if not user or not verify_password(auth.password, user.hashed_password): 
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials") 
    
    token = create_access_token({"sub": user.username, "role": user.role}) 
    return {"access_token": token, "token_type": "bearer"}
@router.post("/register") 
def register(auth: AuthRequest, db: Session = Depends(get_db)): 
    existing_user = db.query(models.User).filter(models.User.username == auth.username).first() 
    if existing_user:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Username already taken") 
    
    hashed_pw = hash_password(auth.password)
    new_user = models.User(username=auth.username, hashed_password=hashed_pw)
    db.add(new_user) 
    db.commit() 
    db.refresh(new_user) 
    
    return {"msg": "User created successfully", "username": new_user.username}  