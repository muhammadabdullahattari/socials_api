from sqlalchemy.orm import Session
from sqlalchemy import select
from fastapi import HTTPException
from app.models.comments import Comment
from app.models.posts import Post
from app.models.users import User
from app.schemas.comment import CommentCreate,CommentUpdate

def create_comment(post_id: int,comment_data: CommentCreate,db: Session,current_user: User):

    post = db.scalar(select(Post).where(Post.id == post_id))

    if not post:
        raise HTTPException(status_code=404,detail="Post not found")

    comment = Comment(content=comment_data.content,owner_id=current_user.id,post_id=post.id)

    db.add(comment)
    db.commit()
    db.refresh(comment)

    return comment

def get_comments(post_id: int, db: Session):

    return db.scalars( select(Comment).where(Comment.post_id == post_id)).all()

def update_comment(comment_id: int,comment_data: CommentUpdate,db: Session, current_user: User):

    comment = db.scalar( select(Comment).where(Comment.id == comment_id))

    if not comment:
        raise HTTPException(status_code=404,detail="Comment not found")

    if comment.owner_id != current_user.id:
        raise HTTPException(status_code=403,detail="You can only edit your own comment.")

    update_data = comment_data.model_dump(
        exclude_unset=True
    )

    for key, value in update_data.items():
        setattr(comment, key, value)

    db.commit()
    db.refresh(comment)

    return comment

def delete_comment(comment_id: int,db: Session,current_user: User):

    comment = db.scalar(select(Comment).where(Comment.id == comment_id))

    if not comment:
        raise HTTPException(status_code=404,detail="Comment not found")
    
    post = db.scalar(select(Post).where(Post.id == comment.post_id))

    if comment.owner_id != current_user.id  and post.owner_id != current_user.id :
        raise HTTPException(status_code=403,detail="You are not authorized to delete this comment.")

    db.delete(comment)
    db.commit()

    return {
        "message": "Comment deleted successfully."
    }