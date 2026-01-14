# 🚀 LinkedIn Automation API

A FastAPI-based LinkedIn automation tool using Playwright for browser automation. Automate messaging, connection requests, and profile scraping while maintaining human-like behavior.

## ⚠️ **IMPORTANT DISCLAIMER**

This tool is for educational purposes only. Use responsibly and in compliance with LinkedIn's Terms of Service. Excessive automation may result in account restrictions or bans.

## ✨ Features

- ✅ **LinkedIn Login** - Username/password or QR code authentication
- ✅ **Cookie Management** - Secure encrypted session storage
- ✅ **Send Messages** - Automated messaging to LinkedIn profiles
- ✅ **Bulk Messaging** - CSV-based bulk messaging with rate limiting
- ✅ **Connection Requests** - Send connection requests with custom notes
- ✅ **Profile Scraping** - Extract profile information (name, headline, company, skills, etc.)

## 📋 Prerequisites

- Python 3.10 or higher
- Google Chrome/Chromium (for Playwright)

## 🛠️ Installation

1. **Clone the repository**
```bash
cd LinkedinAutomation
```

2. **Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Install Playwright browsers**
```bash
playwright install chromium
```

5. **Set up environment variables**
```bash
cp .env.example .env
```

Edit `.env` and add your encryption key:
```bash
# Generate encryption key
python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"

# Add to .env
COOKIE_ENCRYPTION_KEY=your_generated_key_here
```

## 🚀 Usage

### Start the API Server

```bash
uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at `http://localhost:8000`

API documentation: `http://localhost:8000/docs`

### API Endpoints

#### 1. Login to LinkedIn

**POST** `/linkedin/login`

```json
{
  "username": "your_email@example.com",
  "password": "your_password",
  "use_qr": false
}
```

Or use QR code:
```json
{
  "username": "",
  "use_qr": true
}
```

#### 2. Send Message

**POST** `/linkedin/send-message`

```json
{
  "profile_url": "https://www.linkedin.com/in/username/",
  "message": "Hello! This is an automated message."
}
```

#### 3. Bulk Messaging (CSV Upload)

**POST** `/linkedin/bulk-send`

Upload a CSV file with format:
```csv
profile_url,message
https://www.linkedin.com/in/user1/,Hello User 1
https://www.linkedin.com/in/user2/,Hi User 2
```

#### 4. Send Connection Request

**POST** `/linkedin/send-connection`

```json
{
  "profile_url": "https://www.linkedin.com/in/username/",
  "custom_note": "Hi! I'd like to connect with you."
}
```

#### 5. Scrape Profile

**POST** `/linkedin/scrape-profile`

```json
{
  "profile_url": "https://www.linkedin.com/in/username/"
}
```

Response:
```json
{
  "status": "success",
  "data": {
    "name": "John Doe",
    "headline": "Software Engineer",
    "company": "Tech Corp",
    "location": "New York, NY",
    "connections_count": "500+",
    "about": "Experienced software engineer...",
    "skills": ["Python", "JavaScript", "React"],
    "profile_url": "https://www.linkedin.com/in/username/"
  }
}
```

#### 6. Check Status

**GET** `/linkedin/status`

Returns current login status.

## 📁 Project Structure

```
LinkedinAutomation/
├── backend/
│   ├── main.py                 # FastAPI application
│   ├── linkedin/
│   │   ├── login.py           # Login functionality
│   │   ├── message.py         # Messaging functionality
│   │   ├── bulk.py            # Bulk messaging
│   │   ├── connect.py         # Connection requests
│   │   └── scrape.py          # Profile scraping
│   └── utils/
│       └── cookies.py          # Cookie management
├── requirements.txt
├── .env.example
└── README.md
```

## 🔐 Security Features

- ✅ Encrypted cookie storage
- ✅ Environment variable configuration
- ✅ No password logging
- ✅ Secure session management

## ⚡ Rate Limiting & Best Practices

To avoid LinkedIn restrictions:

- **Maximum 40-60 messages per day**
- **5-8 second delays** between messages
- **Random delays** and human-like behavior
- **Avoid repetitive templates**
- **Use headful mode** (LinkedIn detects headless browsers)

## 🐳 Docker (Optional)

Create a `Dockerfile`:

```dockerfile
FROM python:3.10-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    wget \
    gnupg \
    && rm -rf /var/lib/apt/lists/*

# Install Playwright
RUN pip install playwright && playwright install chromium

# Copy requirements and install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application
COPY backend/ ./backend/

EXPOSE 8000

CMD ["uvicorn", "backend.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

## 📝 Example Usage (Python)

```python
import requests

BASE_URL = "http://localhost:8000"

# Login
response = requests.post(f"{BASE_URL}/linkedin/login", json={
    "username": "your_email@example.com",
    "password": "your_password"
})
print(response.json())

# Send message
response = requests.post(f"{BASE_URL}/linkedin/send-message", json={
    "profile_url": "https://www.linkedin.com/in/username/",
    "message": "Hello!"
})
print(response.json())
```

## 🐛 Troubleshooting

### Browser doesn't launch
- Ensure Chromium is installed: `playwright install chromium`
- Check if Chrome/Chromium is available in PATH

### Login fails
- Verify credentials are correct
- Check for 2FA/security challenges (complete manually)
- Try QR code login instead

### Messages not sending
- Check if profile allows messages
- Verify you're logged in: `GET /linkedin/status`
- Check for rate limits

### Cookie errors
- Ensure `COOKIE_ENCRYPTION_KEY` is set in `.env`
- Delete old cookie files and login again

## 📄 License

This project is for educational purposes only. Use at your own risk.

## 🤝 Contributing

Contributions welcome! Please ensure code follows existing patterns and includes comments.

## ⚠️ Legal Notice

This tool automates LinkedIn interactions. Ensure you comply with:
- LinkedIn Terms of Service
- LinkedIn User Agreement
- Applicable data protection laws (GDPR, etc.)

Use responsibly and ethically.

