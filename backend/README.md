# Backend Setup

## Prerequisites
- Python 3.11+
- PostgreSQL 13+

## Installation

1. Create virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Copy `.env.example` to `.env` and update database URL:
```bash
cp .env.example .env
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create database:
```bash
createdb chatbot_builder
```

5. Create tables:
```bash
python -c "
import asyncio
from app.database import engine, Base
from app.models import *

async def init():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

asyncio.run(init())
"
```

6. Run server:
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## API Endpoints

### Workflows
- `POST /api/v1/workflows/` - Create workflow
- `GET /api/v1/workflows/` - List workflows
- `GET /api/v1/workflows/{id}` - Get workflow detail
- `PATCH /api/v1/workflows/{id}` - Update workflow
- `DELETE /api/v1/workflows/{id}` - Delete workflow

### Nodes
- `POST /api/v1/nodes/` - Create node
- `PATCH /api/v1/nodes/{id}` - Update node
- `DELETE /api/v1/nodes/{id}` - Delete node

### Edges
- `POST /api/v1/edges/` - Create edge
- `DELETE /api/v1/edges/{id}` - Delete edge

### Chatbot
- `POST /api/v1/chatbot/ask` - Ask chatbot

## Database Schema

### workflows
- id (UUID, PK)
- name (VARCHAR 255)
- description (TEXT, nullable)
- is_active (BOOLEAN, default true)
- created_at, updated_at (TIMESTAMP)

### nodes
- id (UUID, PK)
- workflow_id (UUID, FK)
- type (VARCHAR 50, CHECK: 'question' OR 'answer')
- content (TEXT)
- ui_x, ui_y (FLOAT)
- created_at, updated_at (TIMESTAMP)

### edges
- id (UUID, PK)
- workflow_id (UUID, FK)
- question_node_id (UUID, FK, UNIQUE)
- answer_node_id (UUID, FK)
- created_at (TIMESTAMP)
