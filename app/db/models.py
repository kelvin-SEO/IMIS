# app/db/models.py
from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, func
from datetime import datetime
from app.db.session import Base 

class APIKey(Base):
    __tablename__ = "api_keys"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    key = Column(String, unique=True, index=True)
    tier = Column(String, default="analyst")  # analyst | professional | institutional
    created_at = Column(DateTime, default=func.now())
    usage_count = Column(Integer, default=0)
    usage_limit = Column(Integer, default=1000)  # default monthly
    
class Metric(Base):
    __tablename__ = "metrics"

    id = Column(Integer, primary_key=True)
    symbol = Column(String, index=True)
    date = Column(DateTime)
    
    predicted_bias = Column(String)
    predicted_confidence = Column(Float)

    realized_direction = Column(String)  # Up / Down / Flat
    brier_score = Column(Float)

    regime = Column(String)

class User(Base): 
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True) 
    username = Column(String, unique=True, index=True) 
    hashed_password = Column(String) 
    role = Column(String, default="analyst")   # analyst / professional / institutional

class Decision(Base): 
    __tablename__ = "decisions"
    id = Column(Integer, primary_key=True, index=True) 
    symbol = Column(String, index=True) 
    bias = Column(String) 
    confidence = Column(Float) 
    regime = Column(String) 
    created_at = Column(DateTime, default=datetime.utcnow) 
    
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    email = Column(String, unique=True)
    hashed_password = Column(String)
    role = Column(String, default="analyst")  
    # analyst | institutional | admin
    created_at = Column(DateTime, default=datetime.utcnow)
    
