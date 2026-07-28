from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class PostResponse(BaseModel):
    id : int
    title : str
    content : str
    owner_id : int
    created_at: datetime
    model_config = {
        "from_attributes": True
    }
    
class PostCreate(BaseModel):
    title: str
    content: str
    
class PatchUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None