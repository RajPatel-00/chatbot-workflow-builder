from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy.orm import selectinload
from uuid import UUID
from ..models.workflow import Workflow
from ..schemas.workflow import WorkflowCreate, WorkflowUpdate


class WorkflowService:
    """Service for workflow operations"""

    @staticmethod
    async def create_workflow(session: AsyncSession, workflow_data: WorkflowCreate) -> Workflow:
        """Create a new workflow"""
        workflow = Workflow(
            name=workflow_data.name,
            description=workflow_data.description,
        )
        session.add(workflow)
        await session.commit()
        await session.refresh(workflow)
        return workflow

    @staticmethod
    async def get_all_workflows(session: AsyncSession) -> list[Workflow]:
        """Get all workflows"""
        result = await session.execute(select(Workflow).order_by(Workflow.created_at.desc()))
        return result.scalars().all()

    @staticmethod
    async def get_workflow_by_id(session: AsyncSession, workflow_id: UUID) -> Workflow | None:
        """Get workflow by ID without relationships"""
        result = await session.execute(select(Workflow).where(Workflow.id == workflow_id))
        return result.scalar_one_or_none()

    @staticmethod
    async def get_workflow_detail(session: AsyncSession, workflow_id: UUID) -> Workflow | None:
        """Get workflow with all nodes and edges (eager loading)"""
        result = await session.execute(
            select(Workflow)
            .where(Workflow.id == workflow_id)
            .options(selectinload(Workflow.nodes), selectinload(Workflow.edges))
        )
        return result.scalar_one_or_none()

    @staticmethod
    async def update_workflow(
        session: AsyncSession, workflow_id: UUID, workflow_data: WorkflowUpdate
    ) -> Workflow | None:
        """Update a workflow"""
        workflow = await WorkflowService.get_workflow_by_id(session, workflow_id)
        if not workflow:
            return None

        if workflow_data.name is not None:
            workflow.name = workflow_data.name
        if workflow_data.description is not None:
            workflow.description = workflow_data.description
        if workflow_data.is_active is not None:
            workflow.is_active = workflow_data.is_active

        await session.commit()
        await session.refresh(workflow)
        return workflow

    @staticmethod
    async def delete_workflow(session: AsyncSession, workflow_id: UUID) -> bool:
        """Delete a workflow"""
        workflow = await WorkflowService.get_workflow_by_id(session, workflow_id)
        if not workflow:
            return False

        await session.delete(workflow)
        await session.commit()
        return True
