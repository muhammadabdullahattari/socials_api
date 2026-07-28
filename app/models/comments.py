from datetime import datetime
from sqlalchemy import Text, DateTime, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database import Base


class Comment(Base):
    __tablename__ = "comments"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    content: Mapped[str] = mapped_column(Text,nullable=False)
    owner_id: Mapped[int] = mapped_column(ForeignKey("users.id",ondelete="CASCADE"),nullable=False,index=True)
    post_id: Mapped[int] = mapped_column(ForeignKey("posts.id",ondelete="CASCADE"),nullable=False,index=True)
    created_at: Mapped[datetime] = mapped_column(DateTime,default=datetime.utcnow, nullable=False )
    updated_at: Mapped[datetime] = mapped_column(DateTime,default=datetime.utcnow,onupdate=datetime.utcnow,nullable=False)
    owner = relationship(
        "User",
        back_populates="comments"
    )
    post = relationship(
        "Post",
        back_populates="comments"
    )