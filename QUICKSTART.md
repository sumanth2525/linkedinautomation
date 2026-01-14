# 🚀 Quick Start Guide

## Step 1: Install Dependencies

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Install Python packages
pip install -r requirements.txt

# Install Playwright browser
playwright install chromium
```

## Step 2: Generate Encryption Key

```bash
python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"
```

Copy the output and create a `.env` file:

```bash
# Create .env file
COOKIE_ENCRYPTION_KEY=paste_your_generated_key_here
```

## Step 3: Start the Server

```bash
# Option 1: Using run.py
python run.py

# Option 2: Using uvicorn directly
uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
```

## Step 4: Access API Documentation

Open your browser and go to:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Step 5: Login to LinkedIn

### Using API (Swagger UI)
1. Go to http://localhost:8000/docs
2. Find `POST /linkedin/login`
3. Click "Try it out"
4. Enter your credentials:
```json
{
  "username": "your_email@example.com",
  "password": "your_password",
  "use_qr": false
}
```
5. Click "Execute"

### Using cURL
```bash
curl -X POST "http://localhost:8000/linkedin/login" \
  -H "Content-Type: application/json" \
  -d '{
    "username": "your_email@example.com",
    "password": "your_password"
  }'
```

## Step 6: Send Your First Message

```bash
curl -X POST "http://localhost:8000/linkedin/send-message" \
  -H "Content-Type: application/json" \
  -d '{
    "profile_url": "https://www.linkedin.com/in/username/",
    "message": "Hello! This is a test message."
  }'
```

## Example: Bulk Messaging

1. Create a CSV file (`messages.csv`):
```csv
profile_url,message
https://www.linkedin.com/in/user1/,Hello User 1!
https://www.linkedin.com/in/user2/,Hi User 2!
```

2. Upload via API:
```bash
curl -X POST "http://localhost:8000/linkedin/bulk-send" \
  -F "file=@messages.csv"
```

## Troubleshooting

### Browser doesn't open
- Make sure Playwright browsers are installed: `playwright install chromium`
- Check if Chrome/Chromium is available

### Login fails
- Verify credentials are correct
- Complete 2FA manually if prompted
- Try QR code login: `{"use_qr": true}`

### Import errors
- Make sure you're in the project root directory
- Verify virtual environment is activated
- Reinstall dependencies: `pip install -r requirements.txt`

## Next Steps

- Read the full [README.md](README.md) for detailed documentation
- Check API endpoints at http://localhost:8000/docs
- Review rate limiting guidelines to avoid account restrictions

