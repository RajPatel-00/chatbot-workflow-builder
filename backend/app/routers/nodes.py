from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from uuid import UUID
from ..database import get_db
from ..schemas.node import NodeCreate, NodeUpdate, NodeResponse
from ..services.node_service import NodeService

router = APIRouter(prefix="/nodes", tags=["nodes"])


@router.post("/", response_model=NodeResponse, status_code=status.HTTP_201_CREATED)
async def create_node(node_data: NodeCreate, session: AsyncSession = Depends(get_db)):
    """Create a new node (question or answer)"""
    try:
        node = await NodeService.create_node(session, node_data)
        return node
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))


@router.get("/workflow/{workflow_id}", response_model=list[NodeResponse])
async def get_workflow_nodes(workflow_id: UUID, session: AsyncSession = Depends(get_db)):
    """Get all nodes for a workflow"""
    try:
        nodes = await NodeService.get_nodes_by_workflow(session, workflow_id)
        return nodes
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))


@router.patch("/{node_id}", response_model=NodeResponse)
async def update_node(node_id: UUID, node_data: NodeUpdate, session: AsyncSession = Depends(get_db)):
    """Update a node"""
    try:
        node = await NodeService.update_node(session, node_id, node_data)
        if not node:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Node not found")
        return node
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))


@router.delete("/{node_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_node(node_id: UUID, session: AsyncSession = Depends(get_db)):
    """Delete a node"""
    try:
        deleted = await NodeService.delete_node(session, node_id)
        if not deleted:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Node not found")
        return None
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))
