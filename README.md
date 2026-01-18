# Q&A Chatbot Workflow Builder

A full-stack application for building, managing, and testing Q&A chatbot workflows. Features an intuitive builder interface and chat tester.

## Project Structure

```
chatbot-builder/
├── backend/          # FastAPI application
│   ├── app/
│   │   ├── main.py              # FastAPI app setup
│   │   ├── config.py            # Configuration
│   │   ├── database.py          # SQLAlchemy setup
│   │   ├── models/              # ORM models
│   │   ├── schemas/             # Pydantic schemas
│   │   ├── services/            # Business logic
│   │   └── routers/             # API endpoints
│   ├── requirements.txt
│   ├── .env.example
│   └── README.md
│
└── frontend/         # Next.js application
    ├── src/
    │   ├── app/                 # Next.js app directory
    │   ├── components/          # React components
    │   └── lib/                 # Utilities and API client
    ├── package.json
    ├── tsconfig.json
    ├── tailwind.config.js
    └── README.md
```

## Tech Stack

### Backend
- **Framework**: FastAPI
- **Language**: Python 3.11+
- **Database**: PostgreSQL with async SQLAlchemy ORM
- **API**: RESTful with async/await

### Frontend
- **Framework**: Next.js 14
- **Language**: TypeScript
- **Styling**: Tailwind CSS
- **HTTP Client**: Axios
- **Icons**: Lucide React

## Database Schema

### Workflows Table
```sql
CREATE TABLE workflows (
  id UUID PRIMARY KEY,
  name VARCHAR(255) NOT NULL,
  description TEXT,
  is_active BOOLEAN DEFAULT true,
  created_at TIMESTAMP,
  updated_at TIMESTAMP
);
```

### Nodes Table
```sql
CREATE TABLE nodes (
  id UUID PRIMARY KEY,
  workflow_id UUID NOT NULL REFERENCES workflows(id),
  type VARCHAR(50) CHECK (type IN ('question', 'answer')),
  content TEXT NOT NULL,
  ui_x FLOAT DEFAULT 0,
  ui_y FLOAT DEFAULT 0,
  created_at TIMESTAMP,
  updated_at TIMESTAMP
);
```

### Edges Table
```sql
CREATE TABLE edges (
  id UUID PRIMARY KEY,
  workflow_id UUID NOT NULL REFERENCES workflows(id),
  question_node_id UUID NOT NULL UNIQUE REFERENCES nodes(id),
  answer_node_id UUID NOT NULL REFERENCES nodes(id),
  created_at TIMESTAMP
);
```

## API Endpoints

### Workflows
- `POST /api/v1/workflows/` - Create workflow
- `GET /api/v1/workflows/` - List all workflows
- `GET /api/v1/workflows/{id}` - Get workflow with nodes and edges
- `PATCH /api/v1/workflows/{id}` - Update workflow
- `DELETE /api/v1/workflows/{id}` - Delete workflow

### Nodes
- `POST /api/v1/nodes/` - Create node (question or answer)
- `PATCH /api/v1/nodes/{id}` - Update node
- `DELETE /api/v1/nodes/{id}` - Delete node

### Edges
- `POST /api/v1/edges/` - Create edge (link question to answer)
- `DELETE /api/v1/edges/{id}` - Delete edge

### Chatbot
- `POST /api/v1/chatbot/ask` - Ask the bot a question
  - Request: `{ workflow_id: UUID, user_question: string }`
  - Response: `{ answer: string, found: boolean }`
  - Logic: Exact match (case-sensitive) on question content

## Quick Start

### Backend Setup

1. Navigate to backend:
```bash
cd backend
```

2. Create virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Copy `.env.example` to `.env`:
```bash
cp .env.example .env
```

4. Update database URL in `.env`:
```
DATABASE_URL=postgresql+asyncpg://user:password@localhost:5432/chatbot_builder
```

5. Create PostgreSQL database:
```bash
createdb chatbot_builder
```

6. Install dependencies:
```bash
pip install -r requirements.txt
```

7. Create tables:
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

8. Run server:
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

API will be available at: http://localhost:8000
Docs: http://localhost:8000/docs

### Frontend Setup

1. Navigate to frontend:
```bash
cd frontend
```

2. Copy `.env.local.example` to `.env.local`:
```bash
cp .env.local.example .env.local
```

3. Install dependencies:
```bash
npm install
```

4. Run development server:
```bash
npm run dev
```

Frontend will be available at: http://localhost:3000

## Features

### Builder View
- ✨ Create and manage workflows
- 📝 Add question and answer nodes separately
- 🔗 Link questions to answers (1:1 relationship)
- ✏️ Edit node content
- 🗑️ Delete nodes with cascade deletion
- 🎨 Beautiful gradient UI with colorful cards
- 📊 Two-column layout (questions left, answers right)

### Tester View
- 💬 Chat interface for testing the bot
- 🎯 Exact match question lookup (case-sensitive)
- 💡 Fallback message: "I don't have idea about it"
- ✨ Message bubbles with avatars
- 🔄 Auto-scroll to latest messages
- 📱 Responsive design

### Key Features
- 🔐 Type-safe with TypeScript
- ⚡ Async/await throughout
- 🏗️ Service layer pattern
- 🛡️ Proper error handling
- 📊 UUID-based IDs
- 🎯 RESTful API design
- 🎨 Vibrant gradients and modern UI
- 📦 Clean separation of concerns

## Example Workflow

1. Create workflow: "Customer Service FAQ"
2. Add questions:
   - "What is your price?"
   - "What are your hours?"
3. Add answers:
   - "Our pricing is $99 per month."
   - "We are open 9 AM to 5 PM, Monday to Friday."
4. Link questions to answers
5. Test in Tester view

## Development Notes

### Backend Code Standards
- ✅ Async/await everywhere
- ✅ Service layer (no business logic in routers)
- ✅ HTTPException for error handling
- ✅ Pydantic schemas for validation
- ✅ SQLAlchemy relationships with lazy="selectin"
- ✅ UUID primary keys
- ✅ PEP 8 compliant

### Frontend Code Standards
- ✅ TypeScript with strict mode
- ✅ React hooks (useState, useEffect, useRef)
- ✅ Proper error handling and loading states
- ✅ Tailwind CSS utilities
- ✅ Component-based architecture
- ✅ No localStorage (API-first)

## Production Deployment

### Backend
```bash
# Build and run with gunicorn
pip install gunicorn
gunicorn app.main:app --workers 4 --worker-class uvicorn.workers.UvicornWorker
```

### Frontend
```bash
# Build for production
npm run build
npm run start
```

## Troubleshooting

### Database Connection Issues
- Ensure PostgreSQL is running
- Check DATABASE_URL in `.env`
- Verify asyncpg is installed: `pip install asyncpg`

### CORS Issues
- Ensure frontend URL is in CORS_ORIGINS in `config.py`
- Default: `http://localhost:3000`

### API Not Found
- Check backend is running on port 8000
- Verify NEXT_PUBLIC_API_URL in `.env.local`

## License

MIT License

## Support

For issues and feature requests, please create an issue in the repository.
