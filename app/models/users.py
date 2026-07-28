from app.database import Base
from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column , relationship


class User(Base):
    
    __tablename__ = "users"
    
    id : Mapped[int] = mapped_column(primary_key = True)
    name : Mapped[str] = mapped_column(String(50))
    email : Mapped[str]= mapped_column(String(250), nullable = False, unique = True , index=True)
    hashed_password: Mapped[str]= mapped_column(nullable = False)
    role : Mapped[str]=mapped_column(String(50),nullable=False,default="user")
    is_active : Mapped[bool] = mapped_column(default=True)
        
    
    posts = relationship(
    "Post",
    back_populates="owner",
    cascade="all, delete-orphan"
    )

    comments = relationship(
        "Comment",
        back_populates="owner",
        cascade="all, delete-orphan"
    )