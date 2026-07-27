from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from fastapi import status
from app.database import get_db
from app.schemas.user import UserResponse , UserPatch , UserUpdate
from app.schemas.auth import UserCreate,UserLogin, Token
from app.services.auth import create_user , authenticate_user
from app.models.users import User
from sqlalchemy import select
from app.dependencies.auth import get_current_user
from fastapi.security import OAuth2PasswordRequestForm


router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/signup",response_model=UserResponse,status_code=201)
def signup(user: UserCreate , db: Session = Depends(get_db)):
    
    print(len(user.password))
    return create_user(db, user)

@router.post("/login",response_model=Token)
def login(form_data: OAuth2PasswordRequestForm = Depends() ,db: Session = Depends(get_db)):
    return authenticate_user(form_data,db)


@router.get("/profile")
def profile(current_user: User = Depends(get_current_user)):
    return current_user


@router.put("/{user_id}", response_model=UserResponse)
@router.put("/profile", response_model=UserResponse)
def update_profile(
    updated_user: UserUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    current_user.name = updated_user.name
    current_user.email = updated_user.email
    db.commit()
    db.refresh(current_user)
    return current_user
        
@router.patch("/profile", response_model=UserResponse)
def patch_profile(
    patch_data: UserPatch,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    update_data = patch_data.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(current_user, key, value)

    db.commit()
    db.refresh(current_user)

    return current_user
        
@router.delete(
    "/{user_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_user(
    user_id: int,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    stmt = select(User).where(
        User.id == user_id
    )

    user = db.scalars(stmt).first()

    if user is None:

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    db.delete(user)

    try:
        db.commit()
        
    except SQLAlchemyError:
        db.rollback()
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        detail="Database error"