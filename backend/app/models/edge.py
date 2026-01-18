import uuid
from datetime import datetime
from sqlalchemy import Column, DateTime, ForeignKey, UniqueConstraint
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from ..database import Base


class Edge(Base):
    """Edge model - represents a link between a question and an answer (1:1 relationship)"""

    __tablename__ = "edges"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    workflow_id = Column(UUID(as_uuid=True), ForeignKey("workflows.id"), nullable=False)
    question_node_id = Column(UUID(as_uuid=True), ForeignKey("nodes.id"), nullable=False)
    answer_node_id = Column(UUID(as_uuid=True), ForeignKey("nodes.id"), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    # One question can only link to ONE answer (1:1 relationship)
    __table_args__ = (UniqueConstraint("question_node_id", name="uq_question_one_answer"),)

    # Relationships
    workflow = relationship("Workflow", back_populates="edges")
    question_node = relationship("Node", back_populates="question_edges", foreign_keys=[question_node_id])
    answer_node = relationship("Node", back_populates="answer_edges", foreign_keys=[answer_node_id])
