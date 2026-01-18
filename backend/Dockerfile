FROM python:3.11-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy app
COPY ./app ./app

# Create tables on startup
CMD ["sh", "-c", "python -m alembic upgrade head || python -c 'import asyncio; from app.database import engine, Base; from app.models import *; asyncio.run(asyncio.get_event_loop().run_until_complete(engine.begin().__aenter__().run_sync(Base.metadata.create_all)))' && uvicorn app.main:app --host 0.0.0.0 --port 8000"]
