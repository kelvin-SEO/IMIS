# app/api/permissions.py
from fastapi import Depends, HTTPException, status 
from app.api.dependencies import get_current_user

def require_role(*roles):
    def role_checker(user=Depends(get_current_user)):
        if user.role not in roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Insufficient permissions"
            )
        return user
    return role_checker
