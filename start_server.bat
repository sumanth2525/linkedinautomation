@echo off
echo ============================================================
echo Starting LinkedIn Automation API Server
echo ============================================================
echo.

REM Check if virtual environment exists
if exist "venv\Scripts\activate.bat" (
    echo Activating virtual environment...
    call venv\Scripts\activate.bat
) else (
    echo Warning: Virtual environment not found.
    echo Make sure dependencies are installed: pip install -r requirements.txt
    echo.
)

echo.
echo Starting server with logging enabled...
echo Server will be available at: http://localhost:8000
echo API Documentation: http://localhost:8000/docs
echo.
echo Press Ctrl+C to stop the server
echo ============================================================
echo.

python run.py

pause

