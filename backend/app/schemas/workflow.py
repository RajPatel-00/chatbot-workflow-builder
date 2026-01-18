from pydantic import BaseModel
from typing import Optional, TYPE_CHECKING
from datetime import datetime
from uuid import UUID


from .node import NodeResponse
from .edge import EdgeResponse


class WorkflowCreate(BaseModel):
    """Schema for creating a workflow"""

    name: str
    description: Optional[str] = None


class WorkflowUpdate(BaseModel):
    """Schema for updating a workflow"""

    name: Optional[str] = None
    description: Optional[str] = None
    is_active: Optional[bool] = None


class WorkflowResponse(BaseModel):
    """Schema for workflow response"""

    id: UUID
    name: str
    description: Optional[str]
    is_active: bool
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class WorkflowDetailResponse(BaseModel):
    """Schema for workflow with nodes and edges"""

    id: UUID
    name: str
    description: Optional[str]
    is_active: bool
    created_at: datetime
    updated_at: datetime

    nodes: list[NodeResponse]
    edges: list[EdgeResponse]

    class Config:
        from_attributes = True
