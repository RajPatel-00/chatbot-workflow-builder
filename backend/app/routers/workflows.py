from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from uuid import UUID
from ..database import get_db
from ..schemas.workflow import WorkflowCreate, WorkflowUpdate, WorkflowResponse, WorkflowDetailResponse
from ..services.workflow_service import WorkflowService

router = APIRouter(prefix="/workflows", tags=["workflows"])


@router.post("/", response_model=WorkflowResponse, status_code=status.HTTP_201_CREATED)
async def create_workflow(workflow_data: WorkflowCreate, session: AsyncSession = Depends(get_db)):
    """Create a new workflow"""
    try:
        workflow = await WorkflowService.create_workflow(session, workflow_data)
        return workflow
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))


@router.get("/", response_model=list[WorkflowResponse])
async def list_workflows(session: AsyncSession = Depends(get_db)):
    """List all workflows"""
    try:
        workflows = await WorkflowService.get_all_workflows(session)
        return workflows
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))


@router.get("/{workflow_id}", response_model=WorkflowDetailResponse)
async def get_workflow(workflow_id: UUID, session: AsyncSession = Depends(get_db)):
    """Get workflow with nodes and edges"""
    try:
        workflow = await WorkflowService.get_workflow_detail(session, workflow_id)
        if not workflow:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Workflow not found")
        return workflow
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))


@router.patch("/{workflow_id}", response_model=WorkflowResponse)
async def update_workflow(
    workflow_id: UUID, workflow_data: WorkflowUpdate, session: AsyncSession = Depends(get_db)
):
    """Update a workflow"""
    try:
        workflow = await WorkflowService.update_workflow(session, workflow_id, workflow_data)
        if not workflow:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Workflow not found")
        return workflow
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))


@router.delete("/{workflow_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_workflow(workflow_id: UUID, session: AsyncSession = Depends(get_db)):
    """Delete a workflow"""
    try:
        deleted = await WorkflowService.delete_workflow(session, workflow_id)
        if not deleted:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Workflow not found")
        return None
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))
