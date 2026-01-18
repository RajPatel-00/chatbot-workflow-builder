from pydantic import BaseModel
from datetime import datetime
from uuid import UUID


class EdgeCreate(BaseModel):
    """Schema for creating an edge"""

    workflow_id: UUID
    question_node_id: UUID
    answer_node_id: UUID


class EdgeResponse(BaseModel):
    """Schema for edge response"""

    id: UUID
    workflow_id: UUID
    question_node_id: UUID
    answer_node_id: UUID
    created_at: datetime

    class Config:
        from_attributes = True
