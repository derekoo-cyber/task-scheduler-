from pydantic import BaseModel
from datetime import datetime
from typing import Optional, Dict

# This is the input part  - what the user sends
class TaskCreate(BaseModel):
    task_type: str
    payload: Dict
    scheduled_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True

# This is the response from what the API should return 
class Task(BaseModel):
    id: int
    task_type: str
    payload: Dict
    scheduled_at: datetime
    status: str
    retries: int
    created_at: datetime
    error_message: Optional[str] = None

    class Config    :
        from_attributes = True