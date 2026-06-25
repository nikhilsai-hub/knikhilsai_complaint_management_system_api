from pydantic import BaseModel
from typing import Optional
class UserBase(BaseModel):
    name: str
    email: str
    phone: str
    role: str
class UserCreate(UserBase):
    pass
class UserUpdate(UserBase):
    pass
class UserResponse(UserBase):
    id: int

    class Config:
        from_attributes = True
class ComplaintBase(BaseModel):
    user_id: int
    title: str
    description: str
    status: Optional[str] = "Pending"
class ComplaintCreate(ComplaintBase):
    pass
class ComplaintUpdate(ComplaintBase):
    pass
class ComplaintStatusUpdate(BaseModel):
    status: str
class ComplaintResponse(ComplaintBase):
    id: int

    class Config:
        from_attributes = True
class ComplaintUpdateBase(BaseModel):
    complaint_id: int
    comments: str
    updated_by: str
class ComplaintUpdateCreate(ComplaintUpdateBase):
    pass
class ComplaintUpdateEdit(BaseModel):
    comments: str
class ComplaintUpdateResponse(ComplaintUpdateBase):
    id: int
    class Config:
        from_attributes = True