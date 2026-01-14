#!/bin/bash

echo "============================================================"
echo "Starting LinkedIn Automation API Server"
echo "============================================================"
echo ""

# Check if virtual environment exists
if [ -d "venv" ]; then
    echo "Activating virtual environment..."
    source venv/bin/activate
else
    echo "Warning: Virtual environment not found."
    echo "Make sure dependencies are installed: pip install -r requirements.txt"
    echo ""
fi

echo ""
echo "Starting server with logging enabled..."
echo "Server will be available at: http://localhost:8000"
echo "API Documentation: http://localhost:8000/docs"
echo ""
echo "Press Ctrl+C to stop the server"
echo "============================================================"
echo ""

python run.py

