import uuid
from datetime import datetime
from sqlalchemy import Column, String, Text, Float, DateTime, ForeignKey, CheckConstraint
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from ..database import Base


class Node(Base):
    """Node model - represents a question or answer"""

    __tablename__ = "nodes"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    workflow_id = Column(UUID(as_uuid=True), ForeignKey("workflows.id"), nullable=False)
    type = Column(String(50), nullable=False)
    content = Column(Text, nullable=False)
    ui_x = Column(Float, default=0.0)
    ui_y = Column(Float, default=0.0)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Constraints
    __table_args__ = (
        CheckConstraint("type IN ('question', 'answer')", name="check_node_type"),
    )

    # Relationships
    workflow = relationship("Workflow", back_populates="nodes")
    question_edges = relationship(
        "Edge", back_populates="question_node", foreign_keys="Edge.question_node_id", cascade="all, delete-orphan"
    )
    answer_edges = relationship(
        "Edge", back_populates="answer_node", foreign_keys="Edge.answer_node_id", cascade="all, delete-orphan"
    )
