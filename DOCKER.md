# Chatbot Builder - Docker Deployment Guide

## Prerequisites
- Docker
- Docker Compose

## Quick Start with Docker Compose

The easiest way to run the entire stack:

```bash
# Start all services
docker-compose up -d

# Check service status
docker-compose ps

# View logs
docker-compose logs -f

# Stop services
docker-compose down
```

Services will be available at:
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs
- Database: localhost:5432

## Building Individual Images

### Backend
```bash
cd backend
docker build -t chatbot-backend .
docker run -p 8000:8000 \
  -e DATABASE_URL=postgresql+asyncpg://user:password@postgres:5432/chatbot_builder \
  chatbot-backend
```

### Frontend
```bash
cd frontend
docker build -t chatbot-frontend .
docker run -p 3000:3000 \
  -e NEXT_PUBLIC_API_URL=http://localhost:8000 \
  chatbot-frontend
```

## Environment Variables

### Backend (.env)
```
DATABASE_URL=postgresql+asyncpg://chatbot_user:chatbot_password@postgres:5432/chatbot_builder
CORS_ORIGINS=["http://localhost:3000"]
API_V1_STR=/api/v1
PROJECT_NAME=Chatbot Builder
```

### Frontend (.env.local)
```
NEXT_PUBLIC_API_URL=http://localhost:8000
```

## Networking

Services communicate via docker-compose network:
- Backend service address: `http://backend:8000`
- Database service address: `postgres:5432`

## Database Management

### Access PostgreSQL
```bash
docker-compose exec postgres psql -U chatbot_user -d chatbot_builder
```

### View data
```sql
SELECT * FROM workflows;
SELECT * FROM nodes;
SELECT * FROM edges;
```

### Backup database
```bash
docker-compose exec postgres pg_dump -U chatbot_user chatbot_builder > backup.sql
```

### Restore database
```bash
docker-compose exec -T postgres psql -U chatbot_user chatbot_builder < backup.sql
```

## Production Deployment

### Environment variables for production
```bash
# Backend
DATABASE_URL=postgresql+asyncpg://prod_user:prod_password@prod_host:5432/chatbot_db
CORS_ORIGINS=["https://yourdomain.com"]

# Frontend
NEXT_PUBLIC_API_URL=https://api.yourdomain.com
```

### Using external PostgreSQL
Modify docker-compose.yml to use external database:
```yaml
  backend:
    environment:
      DATABASE_URL: postgresql+asyncpg://user:pass@external-db.host:5432/chatbot_db
```

### Scaling
```bash
docker-compose up -d --scale backend=3
```

## Troubleshooting

### Postgres connection refused
```bash
# Wait for postgres to be healthy
docker-compose up postgres
# Check health
docker-compose exec postgres pg_isready -U chatbot_user
```

### Port already in use
```bash
# Change ports in docker-compose.yml or use:
docker-compose up -p "8001:8000"  # Change backend port
```

### Database tables not created
```bash
# Manually run seed script
docker-compose exec backend python seed_database.py
```

### Rebuild containers
```bash
docker-compose down -v  # Remove volumes
docker-compose up --build
```
