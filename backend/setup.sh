#!/bin/bash

# Create database
createdb chatbot_builder

# Install dependencies
pip install -r requirements.txt

# Run migrations (create tables)
python -m alembic upgrade head

# Or manually create tables:
# python -c "from app.database import engine; from app.models import *; engine.run_sync(Base.metadata.create_all)"

# Run the server
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
