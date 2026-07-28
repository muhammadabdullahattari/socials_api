from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.dependencies.auth import get_current_user
from app.models.users import User
from app.schemas.comment import CommentCreate,CommentUpdate,CommentResponse
from app.services.comment import create_comment,get_comments,update_comment,delete_comment


router = APIRouter(prefix="/posts",tags=["Comments"])

@router.post("/{post_id}/comments",response_model=CommentResponse)
def create(post_id: int,comment: CommentCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    
    return create_comment(post_id, comment, db, current_user)


@router.get("/{post_id}/comments",response_model=list[CommentResponse])
def read_comments(post_id: int,db: Session = Depends(get_db)):
    return get_comments(post_id,db)

@router.patch("/comments/{comment_id}",response_model=CommentResponse)
def update(comment_id: int,comment: CommentUpdate,db: Session = Depends(get_db),current_user: User = Depends(get_current_user)):
    return update_comment(comment_id,comment,db,current_user)

@router.delete("/comments/{comment_id}")
def delete(comment_id: int,db: Session = Depends(get_db),current_user: User = Depends(get_current_user)):
    return delete_comment(comment_id,db,current_user)