from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from uuid import UUID


class NodeCreate(BaseModel):
    """Schema for creating a node"""

    workflow_id: UUID
    type: str  # "question" or "answer"
    content: str
    ui_x: Optional[float] = 0.0
    ui_y: Optional[float] = 0.0


class NodeUpdate(BaseModel):
    """Schema for updating a node"""

    content: Optional[str] = None
    ui_x: Optional[float] = None
    ui_y: Optional[float] = None


class NodeResponse(BaseModel):
    """Schema for node response"""

    id: UUID
    workflow_id: UUID
    type: str
    content: str
    ui_x: float
    ui_y: float
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
