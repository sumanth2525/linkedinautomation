# 🚀 Commands to Run the Application

## Quick Start Commands

### Option 1: Using run.py (Recommended - Shows logs immediately)

**Windows:**
```bash
python run.py
```

**Linux/Mac:**
```bash
python3 run.py
```

### Option 2: Using uvicorn directly (More verbose logging)

**Windows:**
```bash
uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000 --log-level info
```

**Linux/Mac:**
```bash
uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000 --log-level info
```

### Option 3: Using batch/shell scripts

**Windows:**
```bash
start_server.bat
```

**Linux/Mac:**
```bash
chmod +x start_server.sh
./start_server.sh
```

## 📋 What You'll See When It Starts

When the server starts successfully, you'll see logs like:

```
============================================================
🚀 Starting LinkedIn Automation API Server
============================================================
📍 Server will be available at: http://localhost:8000
📚 API Documentation: http://localhost:8000/docs
🔄 Auto-reload enabled - changes will be detected automatically
============================================================

INFO:     Started server process [12345]
INFO:     Waiting for application startup.
INFO:     🚀 Application startup - Initializing LinkedIn login handler...
INFO:     ✅ LinkedIn login handler initialized
INFO:     📝 Note: Browser will open when you login via /linkedin/login endpoint
INFO:     Application startup complete.
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
INFO:     Started reloader process [12346] using WatchFiles
```

## 🔍 Verify It's Running

1. **Check the logs** - You should see "Uvicorn running on http://0.0.0.0:8000"
2. **Open browser** - Go to http://localhost:8000/docs
3. **Test root endpoint** - Go to http://localhost:8000/ (should show API info)

## 📝 Example: Full Startup Sequence

```bash
# 1. Navigate to project directory
cd C:\Users\suman\OneDrive\Desktop\LinkedinAutomation

# 2. Activate virtual environment (if using one)
venv\Scripts\activate

# 3. Start the server
python run.py
```

## 🛑 Stop the Server

Press `Ctrl+C` in the terminal where the server is running.

## ⚠️ Troubleshooting

### If you see "ModuleNotFoundError":
```bash
pip install -r requirements.txt
```

### If you see "Port already in use":
```bash
# Change port in run.py or use:
uvicorn backend.main:app --reload --host 0.0.0.0 --port 8001
```

### If browser doesn't open for login:
- The browser opens automatically when you call `/linkedin/login` endpoint
- Make sure Playwright browsers are installed: `playwright install chromium`

## 📊 Monitoring Logs

All API requests and responses will be logged automatically. You'll see:
- Request method and path
- Response status codes
- Error messages (if any)
- Browser automation logs

## 🎯 Next Steps After Starting

1. Open http://localhost:8000/docs in your browser
2. Test the `/linkedin/login` endpoint
3. A browser window will open for LinkedIn login
4. After login, cookies will be saved automatically
5. Start using other endpoints (send-message, bulk-send, etc.)

