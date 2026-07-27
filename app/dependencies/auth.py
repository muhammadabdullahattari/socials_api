from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.core.security import oauth2_scheme, verify_access_token
from app.database import get_db
from app.models.users import User


def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    
    payload = verify_access_token(token)
    user_id = payload.get("sub")
    user = db.get(User, int(user_id))
    
    if user is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED , detail="User not found")
    
    return user

def get_current_admin(current_user: User = Depends(get_current_user)):
    
    if current_user.role != "admin":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail="You are not authorized to perform this action")

    return current_user