import secrets
from fastapi import HTTPException, Depends
from app.db.models import APIKey, User
from app.db.session import SessionLocal

def generate_api_key(user_id: int, tier: str, usage_limit: int = 1000) -> str:
    db = SessionLocal()
    key = secrets.token_urlsafe(32)
    api_key = APIKey(
        user_id=user_id,
        key=key,
        tier=tier,
        usage_limit=usage_limit
    )
    db.add(api_key)
    db.commit()
    db.refresh(api_key)
    db.close()
    return key

def verify_api_key(key: str) -> APIKey:
    db = SessionLocal()
    api_key = db.query(APIKey).filter(APIKey.key == key).first()
    db.close()
    if not api_key:
        raise HTTPException(401, "Invalid API key")
    if api_key.usage_count >= api_key.usage_limit:
        raise HTTPException(429, "API usage limit exceeded")
    return api_key

def increment_api_key_usage(key: str):
    db = SessionLocal()
    api_key = db.query(APIKey).filter(APIKey.key == key).first()
    if api_key:
        api_key.usage_count += 1
        db.commit()
    db.close()

def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)) -> User:
    try:
        payload = jwt.decode(
            token,
            settings.SECRET_KEY,
            algorithms=[settings.JWT_ALGORITHM]
        )
        username: str = payload.get("sub")
        if username is None:
            raise HTTPException(status_code=401, detail="Invalid token")
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")

    user = db.query(models.User).filter(models.User.username == username).first()
    if not user:
        raise HTTPException(status_code=401, detail="User not found")

    return user