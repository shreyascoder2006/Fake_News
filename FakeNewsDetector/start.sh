#!/bin/bash

echo "🚀 Starting Fake News Detection App..."
echo

# Check if Python is installed
echo "📋 Checking if Python is installed..."
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed or not in PATH"
    echo "Please install Python 3.8+ from https://python.org"
    exit 1
fi

# Check if Node.js is installed
echo "📋 Checking if Node.js is installed..."
if ! command -v node &> /dev/null; then
    echo "❌ Node.js is not installed or not in PATH"
    echo "Please install Node.js 16+ from https://nodejs.org"
    exit 1
fi

echo
echo "🔧 Setting up the application..."
python3 setup.py
if [ $? -ne 0 ]; then
    echo "❌ Setup failed"
    exit 1
fi

echo
echo "🎉 Setup completed! Starting the application..."
echo

# Start backend in background
echo "🖥️  Starting backend server..."
cd backend
python3 run_server.py &
BACKEND_PID=$!
cd ..

# Wait for backend to start
echo "⏳ Waiting for backend to start..."
sleep 5

# Start frontend
echo "🌐 Starting frontend..."
cd frontend
npm start &
FRONTEND_PID=$!
cd ..

echo
echo "✅ Application started successfully!"
echo "🌐 Frontend: http://localhost:3000"
echo "📡 Backend API: http://localhost:8000"
echo "📚 API Docs: http://localhost:8000/docs"
echo
echo "Press Ctrl+C to stop the application..."

# Function to cleanup on exit
cleanup() {
    echo
    echo "🛑 Stopping application..."
    kill $BACKEND_PID 2>/dev/null
    kill $FRONTEND_PID 2>/dev/null
    echo "👋 Application stopped"
    exit 0
}

# Set trap to cleanup on script exit
trap cleanup SIGINT SIGTERM

# Wait for processes
wait
