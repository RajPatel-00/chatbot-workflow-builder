from pydantic import BaseModel
from uuid import UUID


class ChatbotAskRequest(BaseModel):
    """Schema for chatbot ask request"""

    workflow_id: UUID
    user_question: str


class ChatbotAskResponse(BaseModel):
    """Schema for chatbot ask response"""

    answer: str
    found: bool
