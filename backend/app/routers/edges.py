from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from uuid import UUID
from ..database import get_db
from ..schemas.edge import EdgeCreate, EdgeResponse
from ..services.edge_service import EdgeService

router = APIRouter(prefix="/edges", tags=["edges"])


@router.post("/", response_model=EdgeResponse, status_code=status.HTTP_201_CREATED)
async def create_edge(edge_data: EdgeCreate, session: AsyncSession = Depends(get_db)):
    """Create a new edge (link question to answer)"""
    try:
        edge = await EdgeService.create_edge(session, edge_data)
        return edge
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))


@router.delete("/{edge_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_edge(edge_id: UUID, session: AsyncSession = Depends(get_db)):
    """Delete an edge"""
    try:
        deleted = await EdgeService.delete_edge(session, edge_id)
        if not deleted:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Edge not found")
        return None
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))
