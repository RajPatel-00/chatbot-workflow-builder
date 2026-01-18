#!/bin/bash

# Quick Start Guide - Run this to get everything set up

echo "🚀 Chatbot Builder - Quick Setup"
echo "================================"
echo ""

# Backend Setup
echo "📦 Setting up Backend..."
cd backend

# Create virtual environment
if [ ! -d "venv" ]; then
    echo "  Creating Python virtual environment..."
    python -m venv venv
fi

# Activate virtual environment
source venv/bin/activate

# Install dependencies
echo "  Installing Python dependencies..."
pip install -r requirements.txt

# Copy env file
if [ ! -f ".env" ]; then
    echo "  Creating .env from .env.example..."
    cp .env.example .env
    echo "  ⚠️  Please update DATABASE_URL in .env"
fi

echo "  ✅ Backend dependencies installed"
echo ""

# Return to root
cd ..

# Frontend Setup
echo "📦 Setting up Frontend..."
cd frontend

# Install dependencies
echo "  Installing Node dependencies..."
npm install

# Copy env file
if [ ! -f ".env.local" ]; then
    echo "  Creating .env.local from .env.local.example..."
    cp .env.local.example .env.local
fi

echo "  ✅ Frontend dependencies installed"
echo ""

# Return to root
cd ..

echo "================================"
echo "✅ Setup Complete!"
echo ""
echo "Next steps:"
echo ""
echo "1. Create PostgreSQL database:"
echo "   createdb chatbot_builder"
echo ""
echo "2. Initialize database (from backend directory):"
echo "   python -c \"import asyncio; from app.database import engine, Base; from app.models import *; asyncio.run(asyncio.get_event_loop().run_until_complete(engine.begin().__aenter__().run_sync(Base.metadata.create_all)))\""
echo ""
echo "3. (Optional) Seed sample data:"
echo "   cd backend && python seed_database.py && cd .."
echo ""
echo "4. Start backend (from backend directory):"
echo "   uvicorn app.main:app --reload --port 8000"
echo ""
echo "5. Start frontend (from frontend directory, in new terminal):"
echo "   npm run dev"
echo ""
echo "6. Open http://localhost:3000 in your browser"
echo ""
echo "📚 Documentation:"
echo "   - README.md - Project overview"
echo "   - API.md - API documentation"
echo "   - DOCKER.md - Docker deployment"
echo "   - DEVELOPMENT.md - Development guide"
echo ""
