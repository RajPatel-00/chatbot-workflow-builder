from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from uuid import UUID
from ..models.node import Node
from ..models.workflow import Workflow
from ..schemas.node import NodeCreate, NodeUpdate


class NodeService:
    """Service for node operations"""

    @staticmethod
    async def create_node(session: AsyncSession, node_data: NodeCreate) -> Node:
        """Create a new node"""
        # Verify workflow exists
        result = await session.execute(select(Workflow).where(Workflow.id == node_data.workflow_id))
        if not result.scalar_one_or_none():
            raise ValueError(f"Workflow {node_data.workflow_id} not found")

        # Validate node type
        if node_data.type not in ("question", "answer"):
            raise ValueError(f"Invalid node type: {node_data.type}")

        # Check for duplicate content in the same workflow
        existing = await session.execute(
            select(Node).where(
                Node.workflow_id == node_data.workflow_id,
                Node.content == node_data.content,
                Node.type == node_data.type,
            )
        )
        if existing.scalar_one_or_none():
            raise ValueError(
                f"A {node_data.type} node with this content already exists in this workflow"
            )

        node = Node(
            workflow_id=node_data.workflow_id,
            type=node_data.type,
            content=node_data.content,
            ui_x=node_data.ui_x,
            ui_y=node_data.ui_y,
        )
        session.add(node)
        await session.commit()
        await session.refresh(node)
        return node

    @staticmethod
    async def get_node_by_id(session: AsyncSession, node_id: UUID) -> Node | None:
        """Get node by ID"""
        result = await session.execute(select(Node).where(Node.id == node_id))
        return result.scalar_one_or_none()

    @staticmethod
    async def get_nodes_by_workflow(session: AsyncSession, workflow_id: UUID) -> list[Node]:
        """Get all nodes for a workflow"""
        result = await session.execute(
            select(Node).where(Node.workflow_id == workflow_id).order_by(Node.created_at)
        )
        return result.scalars().all()

    @staticmethod
    async def update_node(session: AsyncSession, node_id: UUID, node_data: NodeUpdate) -> Node | None:
        """Update a node"""
        node = await NodeService.get_node_by_id(session, node_id)
        if not node:
            return None

        if node_data.content is not None:
            node.content = node_data.content
        if node_data.ui_x is not None:
            node.ui_x = node_data.ui_x
        if node_data.ui_y is not None:
            node.ui_y = node_data.ui_y

        await session.commit()
        await session.refresh(node)
        return node

    @staticmethod
    async def delete_node(session: AsyncSession, node_id: UUID) -> bool:
        """Delete a node (cascade deletes edges)"""
        node = await NodeService.get_node_by_id(session, node_id)
        if not node:
            return False

        await session.delete(node)
        await session.commit()
        return True
