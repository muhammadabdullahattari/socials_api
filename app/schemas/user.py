from pydantic import BaseModel, EmailStr, Field
from typing import Optional


class UserResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    model_config = {"from_attributes": True}
    
    
class UserRead(BaseModel):
    id: int
    name: str
    email: EmailStr
    role: str

    model_config = {"from_attributes": True}
    
    
class UserUpdate(BaseModel):

    name: str
    email: EmailStr


class UserPatch(BaseModel):

    name: Optional[str] = None
    email: Optional[EmailStr] = None
  