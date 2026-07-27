from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.dependencies.auth import get_current_admin
from app.models.users import User
from app.schemas.user import UserRead
from app.services.admin import get_all_users

router = APIRouter(prefix="/admin",tags=["Admin"])

@router.get("/users",response_model=list[UserRead])
def read_all_users(db: Session = Depends(get_db),admin: User = Depends(get_current_admin)):
    
    return get_all_users(db)
