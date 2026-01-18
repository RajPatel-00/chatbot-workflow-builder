"""
Database seeding script - creates sample data for testing
Run with: python seed_database.py
"""

import asyncio
import uuid
from app.database import AsyncSessionLocal, engine, Base
from app.models.workflow import Workflow
from app.models.node import Node
from app.models.edge import Edge


async def seed_database():
    """Create sample data"""
    # Create tables
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    # Create session
    async with AsyncSessionLocal() as session:
        # Create workflow
        workflow = Workflow(
            id=uuid.uuid4(),
            name="Customer Service FAQ",
            description="Common customer service questions and answers",
            is_active=True,
        )
        session.add(workflow)
        await session.flush()

        # Create question nodes
        q1 = Node(
            id=uuid.uuid4(),
            workflow_id=workflow.id,
            type="question",
            content="What is your price?",
            ui_x=100,
            ui_y=100,
        )

        q2 = Node(
            id=uuid.uuid4(),
            workflow_id=workflow.id,
            type="question",
            content="What are your hours?",
            ui_x=100,
            ui_y=200,
        )

        # Create answer nodes
        a1 = Node(
            id=uuid.uuid4(),
            workflow_id=workflow.id,
            type="answer",
            content="Our pricing is $99 per month.",
            ui_x=500,
            ui_y=100,
        )

        a2 = Node(
            id=uuid.uuid4(),
            workflow_id=workflow.id,
            type="answer",
            content="We are open 9 AM to 5 PM, Monday to Friday.",
            ui_x=500,
            ui_y=200,
        )

        session.add_all([q1, q2, a1, a2])
        await session.flush()

        # Create edges (links)
        e1 = Edge(
            id=uuid.uuid4(),
            workflow_id=workflow.id,
            question_node_id=q1.id,
            answer_node_id=a1.id,
        )

        e2 = Edge(
            id=uuid.uuid4(),
            workflow_id=workflow.id,
            question_node_id=q2.id,
            answer_node_id=a2.id,
        )

        session.add_all([e1, e2])

        # Commit
        await session.commit()

        print("✅ Database seeded successfully!")
        print(f"  - Created workflow: {workflow.name}")
        print(f"  - Created {len([q1, q2])} questions")
        print(f"  - Created {len([a1, a2])} answers")
        print(f"  - Created {len([e1, e2])} links")


if __name__ == "__main__":
    asyncio.run(seed_database())
