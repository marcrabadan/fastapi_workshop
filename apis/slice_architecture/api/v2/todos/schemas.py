from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class TodoCreateV2(BaseModel):
    title: str
    description: Optional[str] = None
    priority: Optional[int] = None
    due_date: Optional[datetime] = None

class TodoReadV2(BaseModel):
    id: int
    title: str
    description: Optional[str] = None
    completed: bool
    created_at: datetime
    
    priority: Optional[int] = None
    due_date: Optional[datetime] = None

    model_config = {"from_attributes": True}

class TodoUpdateV2(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    completed: Optional[bool] = None
    priority: Optional[int] = None
    due_date: Optional[datetime] = None
