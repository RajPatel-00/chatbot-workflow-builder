from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from ..database import get_db
from ..schemas.chatbot import ChatbotAskRequest, ChatbotAskResponse
from ..services.chatbot_service import ChatbotService

router = APIRouter(prefix="/chatbot", tags=["chatbot"])


@router.post("/ask", response_model=ChatbotAskResponse)
async def ask_chatbot(request: ChatbotAskRequest, session: AsyncSession = Depends(get_db)):
    """Ask the chatbot a question"""
    try:
        answer, found = await ChatbotService.ask(session, request.workflow_id, request.user_question)
        return ChatbotAskResponse(answer=answer, found=found)
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))
