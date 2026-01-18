# Development Guide

## Project Overview

This is a full-stack Q&A Chatbot Workflow Builder application built with:
- **Backend**: FastAPI + PostgreSQL (async)
- **Frontend**: Next.js 14 + TypeScript + Tailwind CSS

## Architecture

### Backend Architecture

```
routers (API endpoints)
    ↓
services (business logic)
    ↓
models (database ORM)
    ↓
database (PostgreSQL)
```

### Frontend Architecture

```
page.tsx (Next.js page)
    ↓
ChatbotBuilder.tsx (main component)
    ↓
lib/api.ts (API client)
    ↓
Backend API
```

## Development Setup

### Backend Development

1. **Setup**
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
```

2. **Database**
```bash
createdb chatbot_builder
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

3. **Run**
```bash
uvicorn app.main:app --reload --port 8000
```

### Frontend Development

1. **Setup**
```bash
cd frontend
npm install
cp .env.local.example .env.local
```

2. **Run**
```bash
npm run dev
```

## Code Structure

### Backend

```
app/
├── main.py              # FastAPI app, CORS, routers
├── config.py            # Pydantic settings
├── database.py          # SQLAlchemy async setup
│
├── models/              # ORM models
│   ├── workflow.py
│   ├── node.py
│   └── edge.py
│
├── schemas/             # Pydantic schemas (DTO)
│   ├── workflow.py
│   ├── node.py
│   ├── edge.py
│   └── chatbot.py
│
├── services/            # Business logic
│   ├── workflow_service.py
│   ├── node_service.py
│   ├── edge_service.py
│   └── chatbot_service.py
│
└── routers/             # API endpoints
    ├── workflows.py
    ├── nodes.py
    ├── edges.py
    └── chatbot.py
```

### Frontend

```
src/
├── app/
│   ├── page.tsx         # Home page
│   ├── layout.tsx       # Root layout
│   └── globals.css      # Global styles
│
├── components/
│   └── ChatbotBuilder.tsx  # Main component (2 views)
│
└── lib/
    └── api.ts           # Axios API client
```

## Key Concepts

### 1:1 Node Relationship
- One question node can only link to ONE answer node
- Enforced by UNIQUE constraint on `edges.question_node_id`
- Prevents errors when creating edges

### Exact Match Lookup
- User question must match node content EXACTLY
- Case-sensitive
- No fuzzy matching or partial matching
- Returns default message if no match found

### Async Throughout
- All database operations use async/await
- Services return coroutines
- Routers use async functions
- Frontend uses async API calls

## Adding New Endpoints

### 1. Define Schema (schemas/example.py)
```python
from pydantic import BaseModel

class ExampleRequest(BaseModel):
    field1: str
    field2: int
```

### 2. Create Service (services/example_service.py)
```python
class ExampleService:
    @staticmethod
    async def do_something(session: AsyncSession, data: str):
        # Business logic here
        return result
```

### 3. Add Router (routers/example.py)
```python
from fastapi import APIRouter

router = APIRouter(prefix="/example", tags=["example"])

@router.post("/")
async def example(data: ExampleRequest, session: AsyncSession = Depends(get_db)):
    result = await ExampleService.do_something(session, data.field1)
    return result
```

### 4. Include Router (main.py)
```python
from app.routers import example_router

app.include_router(example_router, prefix=settings.API_V1_STR)
```

## Testing

### Manual Testing with curl

```bash
# Create workflow
curl -X POST http://localhost:8000/api/v1/workflows/ \
  -H "Content-Type: application/json" \
  -d '{"name": "Test", "description": "Test workflow"}'

# Create question node
curl -X POST http://localhost:8000/api/v1/nodes/ \
  -H "Content-Type: application/json" \
  -d '{
    "workflow_id": "UUID_HERE",
    "type": "question",
    "content": "Hello?"
  }'
```

### Using Swagger UI
Visit `http://localhost:8000/docs` for interactive API documentation.

## Common Development Tasks

### Add a New Node Field
1. Add column to `Node` model in `models/node.py`
2. Add field to `NodeCreate` and `NodeResponse` schemas
3. Update services if needed

### Change Database URL
Update `DATABASE_URL` in `.env` and restart backend.

### Add Frontend Validation
Add validation to `lib/api.ts` schemas or in component.

### Fix CORS Issues
Check `CORS_ORIGINS` in `backend/app/config.py` includes frontend URL.

## Performance Tips

### Backend
- Use `selectinload()` for relationships to avoid N+1 queries
- Index frequently queried columns (workflow_id, type)
- Use async all the way (no blocking I/O)

### Frontend
- Memoize expensive computations
- Lazy load components if app grows
- Use React.memo for stable components

## Debugging

### Backend
```python
# Add logging
import logging
logger = logging.getLogger(__name__)
logger.debug(f"Value: {value}")
```

### Frontend
```typescript
console.log('Debug:', value);
// Use React DevTools for component inspection
```

### Database
```bash
# Connect to database
psql chatbot_builder

# View tables
\dt

# Query data
SELECT * FROM workflows;
```

## Deployment Checklist

### Backend
- [ ] Update `DATABASE_URL` to production database
- [ ] Update `CORS_ORIGINS` to production domain
- [ ] Set `ENVIRONMENT=production`
- [ ] Enable SSL/HTTPS
- [ ] Add authentication (JWT/API keys)
- [ ] Add rate limiting
- [ ] Configure logging
- [ ] Use Gunicorn or similar ASGI server

### Frontend
- [ ] Update `NEXT_PUBLIC_API_URL` to production API
- [ ] Run `npm run build`
- [ ] Test production build: `npm start`
- [ ] Enable HTTPS
- [ ] Configure CDN for static assets
- [ ] Set up error tracking (Sentry, etc.)

## Database Migrations

Currently, tables are created from models. For production, use Alembic:

```bash
# Initialize Alembic
alembic init migrations

# Create migration
alembic revision --autogenerate -m "Add field"

# Apply migration
alembic upgrade head
```

## Environment Variables

### Backend (.env)
```
DATABASE_URL=postgresql+asyncpg://user:pass@localhost:5432/chatbot_builder
API_V1_STR=/api/v1
PROJECT_NAME=Chatbot Builder
CORS_ORIGINS=["http://localhost:3000"]
ENVIRONMENT=development
```

### Frontend (.env.local)
```
NEXT_PUBLIC_API_URL=http://localhost:8000
NODE_ENV=development
```

## Common Issues and Solutions

### Issue: "workflow not found"
**Cause**: Invalid workflow_id UUID
**Solution**: Ensure you're using valid UUIDs returned from API

### Issue: "Port already in use"
**Solution**: 
```bash
# Backend: Use different port
uvicorn app.main:app --port 8001

# Frontend: Different port
PORT=3001 npm run dev
```

### Issue: "Database connection refused"
**Solution**:
- Ensure PostgreSQL is running
- Check DATABASE_URL is correct
- Verify asyncpg is installed: `pip install asyncpg`

### Issue: "CORS error"
**Solution**:
- Add frontend URL to CORS_ORIGINS in config.py
- Restart backend
- Check browser console for exact error

## Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Next.js Documentation](https://nextjs.org/docs)
- [SQLAlchemy Async](https://docs.sqlalchemy.org/en/20/orm/extensions/asyncio.html)
- [Tailwind CSS](https://tailwindcss.com/docs)
- [TypeScript Handbook](https://www.typescriptlang.org/docs/)

## Git Workflow

```bash
# Create feature branch
git checkout -b feature/add-feature

# Make changes
git add .
git commit -m "feat: add feature"

# Push and create PR
git push origin feature/add-feature
```

## Code Style

### Python
- PEP 8 compliant
- Type hints everywhere
- Descriptive variable names
- Comment complex logic

### TypeScript
- Strict mode enabled
- Proper types everywhere
- Use interfaces for data structures
- Arrow functions preferred

## Questions?

Check the README.md, API.md, or DOCKER.md for more information.
