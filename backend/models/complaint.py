from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

# ✅ Model for creating a complaint
class ComplaintCreate(BaseModel):
    title: str
    description: str
    location: str
    image_url: Optional[str] = None  # Optional image URL
    created_at: datetime = Field(default_factory=datetime.utcnow)
    status: str = Field(default="Pending")

# ✅ Model for returning a complaint from DB
class ComplaintResponse(ComplaintCreate):
    id: str  # Will store MongoDB _id as string
