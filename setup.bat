@echo off
REM Quick Start Guide for Windows

echo.
echo 🚀 Chatbot Builder - Quick Setup (Windows)
echo ==========================================
echo.

REM Backend Setup
echo 📦 Setting up Backend...
cd backend

REM Create virtual environment
if not exist "venv" (
    echo   Creating Python virtual environment...
    python -m venv venv
)

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Install dependencies
echo   Installing Python dependencies...
pip install -r requirements.txt

REM Copy env file
if not exist ".env" (
    echo   Creating .env from .env.example...
    copy .env.example .env
    echo   ⚠️  Please update DATABASE_URL in .env
)

echo   ✅ Backend dependencies installed
echo.

REM Return to root
cd ..

REM Frontend Setup
echo 📦 Setting up Frontend...
cd frontend

REM Install dependencies
echo   Installing Node dependencies...
call npm install

REM Copy env file
if not exist ".env.local" (
    echo   Creating .env.local from .env.local.example...
    copy .env.local.example .env.local
)

echo   ✅ Frontend dependencies installed
echo.

REM Return to root
cd ..

echo ==========================================
echo ✅ Setup Complete!
echo.
echo Next steps:
echo.
echo 1. Create PostgreSQL database:
echo    createdb chatbot_builder
echo.
echo 2. Initialize database (run from backend directory):
echo    python -c "import asyncio; from app.database import engine, Base; from app.models import *; asyncio.run(asyncio.get_event_loop().run_until_complete(engine.begin().__aenter__().run_sync(Base.metadata.create_all)))"
echo.
echo 3. (Optional) Seed sample data:
echo    cd backend ^&^& python seed_database.py ^&^& cd ..
echo.
echo 4. Start backend (from backend directory):
echo    uvicorn app.main:app --reload --port 8000
echo.
echo 5. Start frontend (from frontend directory, in new terminal):
echo    npm run dev
echo.
echo 6. Open http://localhost:3000 in your browser
echo.
echo 📚 Documentation:
echo    - README.md - Project overview
echo    - API.md - API documentation
echo    - DOCKER.md - Docker deployment
echo    - DEVELOPMENT.md - Development guide
echo.
pause
