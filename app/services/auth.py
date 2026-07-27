from sqlalchemy.orm import Session
from app.models import User
from app.schemas.auth import UserCreate , UserLogin
from app.core.security import hash_password,verify_password
from sqlalchemy import select
from fastapi import HTTPException, status
from app.core.security import create_access_token
from fastapi.security import OAuth2PasswordRequestForm


def create_user(db: Session, user_data: UserCreate):    
    
    hashed = hash_password(user_data.password)
    existing_email = db.scalars(select(User).where(User.email == user_data.email)).first()

    if existing_email:
        raise HTTPException(status_code=409,detail="Email already registered")
    
    user = User(name=user_data.name, email=user_data.email, hashed_password=hashed)
    
    db.add(user)
    db.commit()
    db.refresh(user)
    
    return user


def authenticate_user(form_data : OAuth2PasswordRequestForm ,db: Session):
    
    user = db.scalars(select(User).where(User.email == form_data.username)).first()
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials"
        )
    
    if not verify_password(form_data.password,user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials"
        )
        
    access_token = create_access_token(data={"sub": str(user.id),"role": user.role})
    
    return { "access_token": access_token , "token_type": "bearer" }