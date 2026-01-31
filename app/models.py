from database import Base
from sqlalchemy import Column, Integer, Boolean, String, JSON, DateTime
from sqlalchemy.sql import func
import enum

class TaskStatus(str, enum.Enum):
    PENDING = 'pending'
    RUNNING = 'running'
    FAILED = 'failed'
    COMPLETED = 'completed'

class Task(Base):
    __tablename__='tasks'
    id= Column(Integer, primary_key=True, index=True)
    task_type= Column(String(50))
    payload= Column(JSON)
    scheduled_at= Column(DateTime, index=True)
    status = Column(String, default=TaskStatus.PENDING.value)
    retries= Column(Integer, default=0)
    created_at= Column(DateTime(timezone=True), server_default=func.now())

    def __repr__(self):
        return f"<Task(id={self.id}, type='{self.task_type}', status='{self.status}')>"