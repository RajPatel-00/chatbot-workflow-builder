from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy.orm import selectinload
from uuid import UUID
from ..models.edge import Edge
from ..models.node import Node
from ..models.workflow import Workflow
from ..schemas.edge import EdgeCreate


class EdgeService:
    """Service for edge operations"""

    @staticmethod
    async def create_edge(session: AsyncSession, edge_data: EdgeCreate) -> Edge:
        """Create a new edge (link question to answer)"""
        # Verify workflow exists
        result = await session.execute(select(Workflow).where(Workflow.id == edge_data.workflow_id))
        if not result.scalar_one_or_none():
            raise ValueError(f"Workflow {edge_data.workflow_id} not found")

        # Verify both nodes exist and belong to the workflow
        question_node = await session.execute(
            select(Node).where(
                Node.id == edge_data.question_node_id, Node.workflow_id == edge_data.workflow_id
            )
        )
        if not question_node.scalar_one_or_none():
            raise ValueError(f"Question node {edge_data.question_node_id} not found in workflow")

        answer_node = await session.execute(
            select(Node).where(Node.id == edge_data.answer_node_id, Node.workflow_id == edge_data.workflow_id)
        )
        if not answer_node.scalar_one_or_none():
            raise ValueError(f"Answer node {edge_data.answer_node_id} not found in workflow")

        # Check if question node already has an edge (1:1 constraint)
        existing_edge = await session.execute(
            select(Edge).where(Edge.question_node_id == edge_data.question_node_id)
        )
        if existing_edge.scalar_one_or_none():
            raise ValueError("Question node already has an answer linked to it")

        edge = Edge(
            workflow_id=edge_data.workflow_id,
            question_node_id=edge_data.question_node_id,
            answer_node_id=edge_data.answer_node_id,
        )
        session.add(edge)
        await session.commit()
        await session.refresh(edge)
        return edge

    @staticmethod
    async def get_edge_by_id(session: AsyncSession, edge_id: UUID) -> Edge | None:
        """Get edge by ID"""
        result = await session.execute(select(Edge).where(Edge.id == edge_id))
        return result.scalar_one_or_none()

    @staticmethod
    async def get_edges_by_workflow(session: AsyncSession, workflow_id: UUID) -> list[Edge]:
        """Get all edges for a workflow"""
        result = await session.execute(
            select(Edge)
            .where(Edge.workflow_id == workflow_id)
            .options(selectinload(Edge.question_node), selectinload(Edge.answer_node))
        )
        return result.scalars().all()

    @staticmethod
    async def delete_edge(session: AsyncSession, edge_id: UUID) -> bool:
        """Delete an edge"""
        edge = await EdgeService.get_edge_by_id(session, edge_id)
        if not edge:
            return False

        await session.delete(edge)
        await session.commit()
        return True
