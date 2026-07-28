from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class CommentResponse(BaseModel):
    id: int
    content: str
    owner_id: int
    post_id: int
    created_at: datetime
    updated_at: datetime

    model_config = {
        "from_attributes": True
    }

class CommentCreate(BaseModel):
    content: str
    
class CommentUpdate(BaseModel):
    content: Optional[str] = None