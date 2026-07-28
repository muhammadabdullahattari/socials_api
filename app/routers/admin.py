from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.dependencies.auth import get_current_admin
from app.models.users import User
from app.schemas.user import UserRead, UserUpdate, UserPatch
from app.services.admin import (
    get_all_users,
    get_user_by_id,
    update_user,
    patch_user,
    delete_user
)

router = APIRouter(prefix="/admin",tags=["Admin"])

@router.get("/users",response_model=list[UserRead])
def read_all_users(db: Session = Depends(get_db),admin: User = Depends(get_current_admin)):
    
    return get_all_users(db)


@router.get("/users/{user_id}", response_model=UserRead)
def read_user(
    user_id: int,
    db: Session = Depends(get_db),
    admin: User = Depends(get_current_admin)
):
    return get_user_by_id(db, user_id)


@router.put("/users/{user_id}", response_model=UserRead)
def admin_update_user(
    user_id: int,
    updated_user: UserUpdate,
    db: Session = Depends(get_db),
    admin: User = Depends(get_current_admin)
):
    return update_user(db, user_id, updated_user)


@router.patch("/users/{user_id}", response_model=UserRead)
def admin_patch_user(
    user_id: int,
    patch_data: UserPatch,
    db: Session = Depends(get_db),
    admin: User = Depends(get_current_admin)
):
    return patch_user(db, user_id, patch_data)


@router.delete(
    "/users/{user_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def admin_delete_user(
    user_id: int,
    db: Session = Depends(get_db),
    admin: User = Depends(get_current_admin)
):
    delete_user(db, user_id)