@echo off
echo 🚀 Starting Fake News Detection App...
echo.

echo 📋 Checking if Python is installed...
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://python.org
    pause
    exit /b 1
)

echo 📋 Checking if Node.js is installed...
node --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Node.js is not installed or not in PATH
    echo Please install Node.js 16+ from https://nodejs.org
    pause
    exit /b 1
)

echo.
echo 🔧 Setting up the application...
python setup.py
if errorlevel 1 (
    echo ❌ Setup failed
    pause
    exit /b 1
)

echo.
echo 🎉 Setup completed! Starting the application...
echo.

echo 🖥️  Starting backend server...
start "Backend Server" cmd /k "cd backend && python run_server.py"

echo ⏳ Waiting for backend to start...
timeout /t 5 /nobreak >nul

echo 🌐 Starting frontend...
start "Frontend" cmd /k "cd frontend && npm start"

echo.
echo ✅ Application started successfully!
echo 🌐 Frontend: http://localhost:3000
echo 📡 Backend API: http://localhost:8000
echo 📚 API Docs: http://localhost:8000/docs
echo.
echo Press any key to exit...
pause >nul
