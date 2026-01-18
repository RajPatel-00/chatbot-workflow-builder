from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy.orm import selectinload
from uuid import UUID
from ..models.workflow import Workflow
from ..models.node import Node
from ..models.edge import Edge


class ChatbotService:
    """Service for chatbot operations"""

    @staticmethod
    async def ask(session: AsyncSession, workflow_id: UUID, user_question: str) -> tuple[str, bool]:
        """
        Ask the chatbot a question. Returns (answer, found).
        Logic: Exact match (case-sensitive) on question node content.
        If found, return connected answer via edge.
        If not found, return "I don't have idea about it".
        """
        # Get workflow with all nodes and edges
        result = await session.execute(
            select(Workflow)
            .where(Workflow.id == workflow_id)
            .options(selectinload(Workflow.nodes), selectinload(Workflow.edges))
        )
        workflow = result.scalar_one_or_none()

        if not workflow:
            return "I don't have idea about it", False

        # Find matching question node (exact match, case-sensitive)
        question_node = None
        for node in workflow.nodes:
            if node.type == "question" and node.content == user_question:
                question_node = node
                break

        if not question_node:
            return "I don't have idea about it", False

        # Find edge linked to this question
        edge = None
        for e in workflow.edges:
            if e.question_node_id == question_node.id:
                edge = e
                break

        if not edge:
            return "I don't have idea about it", False

        # Get answer node
        answer_node = None
        for node in workflow.nodes:
            if node.id == edge.answer_node_id:
                answer_node = node
                break

        if not answer_node:
            return "I don't have idea about it", False

        return answer_node.content, True
