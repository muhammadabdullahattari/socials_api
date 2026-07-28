from sqlalchemy.orm import Session
from sqlalchemy import select
from fastapi import HTTPException, status
from app.models.posts import Post
from app.models.users import User
from app.schemas.post import PostCreate, PatchUpdate

def create_post(db: Session,post_data: PostCreate,current_user: User ):

    post = Post(title=post_data.title, content=post_data.content, owner_id=current_user.id)

    db.add(post)
    db.commit()
    db.refresh(post)

    return post

def get_posts(db: Session):

    return db.scalars(select(Post)).all()

def get_post( post_id: int,db: Session):

    post = db.scalar(select(Post).where(Post.id == post_id))

    if not post:
        raise HTTPException( status_code=status.HTTP_404_NOT_FOUND, detail="Post not found")
        
    return post

def patch_post(post_id: int,post_data: PatchUpdate,db: Session,current_user: User):

    post = db.scalar(select(Post).where(Post.id == post_id) )

    if not post:
        raise HTTPException(status_code=404,detail="Post not found")

    if post.owner_id != current_user.id:
        raise HTTPException(status_code=403,detail="You can only update your own post.")

    update_data = post_data.model_dump(exclude_unset=True )

    for key, value in update_data.items():
        setattr(post, key, value)

    db.commit()
    db.refresh(post)

    return post

def delete_post( post_id: int, db: Session, current_user: User):

    post = db.scalar( select(Post).where(Post.id == post_id))

    if not post:
        raise HTTPException(status_code=404,detail="Post not found")

    if post.owner_id != current_user.id:
        raise HTTPException(status_code=403,detail="You can only delete your own post.")

    db.delete(post)
    db.commit()

    return { "message": "Post deleted successfully."}