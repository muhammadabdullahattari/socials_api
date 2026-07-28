from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.dependencies.auth import get_current_user
from app.models.users import User
from app.schemas.post import PostCreate,PatchUpdate,PostResponse
from app.services.post import create_post,get_posts,get_post,patch_post,delete_post


router = APIRouter(prefix="/posts",tags=["Posts"])

@router.post("/",response_model=PostResponse, status_code=status.HTTP_201_CREATED)
def create(post: PostCreate,db: Session = Depends(get_db),current_user: User = Depends(get_current_user)):
    
    return create_post(db,post, current_user)

@router.get("/",response_model=list[PostResponse])
def read_posts(db: Session = Depends(get_db)):
    
    return get_posts(db)

@router.get("/{post_id}",response_model=PostResponse)
def read_post(post_id: int,db: Session = Depends(get_db)):
    
    return get_post(post_id, db)
    
@router.patch("/{post_id}",response_model=PostResponse)
def edit_post(post_id: int,post: PatchUpdate,db: Session = Depends(get_db),current_user: User = Depends(get_current_user)):
    return patch_post(post_id,post,db,current_user)

@router.delete("/{post_id}")
def delete(post_id: int,db: Session = Depends(get_db),current_user: User = Depends(get_current_user)):
    return delete_post(post_id,db,current_user)