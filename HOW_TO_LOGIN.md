# 🔐 How to Login to LinkedIn

## ⚠️ Important: Login is NOT Automatic

The application **does NOT** automatically log into LinkedIn when it starts. You need to manually trigger the login via the API endpoint.

## 📋 Step-by-Step Login Process

### Step 1: Start the Server

```bash
python run.py
```

You'll see:
```
INFO: ✅ LinkedIn login handler initialized
INFO: 📝 Note: Browser will open when you login via /linkedin/login endpoint
```

**No browser opens yet!** This is normal.

### Step 2: Login via API

You have **3 options** to login:

---

## Option 1: Using Swagger UI (Easiest - Visual Interface)

1. **Open browser**: Go to http://localhost:8000/docs
2. **Find** `POST /linkedin/login` endpoint
3. **Click** "Try it out"
4. **Enter** your credentials:
```json
{
  "username": "your_email@example.com",
  "password": "your_password",
  "use_qr": false
}
```
5. **Click** "Execute"
6. **Browser window opens** - LinkedIn login page appears
7. **Complete login** - Enter credentials if needed, handle 2FA if required
8. **Success!** - Cookies are saved automatically

---

## Option 2: Using cURL (Command Line)

```bash
curl -X POST "http://localhost:8000/linkedin/login" \
  -H "Content-Type: application/json" \
  -d '{
    "username": "your_email@example.com",
    "password": "your_password",
    "use_qr": false
  }'
```

**What happens:**
- Browser window opens automatically
- LinkedIn login page loads
- Credentials are filled automatically
- You may need to complete 2FA manually
- Cookies are saved after successful login

---

## Option 3: QR Code Login (More Secure)

```bash
curl -X POST "http://localhost:8000/linkedin/login" \
  -H "Content-Type: application/json" \
  -d '{
    "username": "",
    "use_qr": true
  }'
```

**What happens:**
- Browser window opens
- QR code appears on screen
- Scan with your LinkedIn mobile app
- Login completes automatically
- Cookies are saved

---

## 🔄 After Login

Once logged in successfully:

1. **Cookies are saved** to `linkedin_cookies.enc` (encrypted)
2. **Session persists** - You don't need to login again until cookies expire
3. **Browser stays open** - You can use other endpoints now

## ✅ Verify Login Status

Check if you're logged in:

```bash
curl http://localhost:8000/linkedin/status
```

Or visit: http://localhost:8000/linkedin/status

Response:
```json
{
  "logged_in": true,
  "status": "active"
}
```

## 🎯 Next Steps After Login

Once logged in, you can use:

- `POST /linkedin/send-message` - Send messages
- `POST /linkedin/bulk-send` - Bulk messaging
- `POST /linkedin/send-connection` - Send connection requests
- `POST /linkedin/scrape-profile` - Scrape profiles

## ⚠️ Important Notes

1. **Browser opens on login** - A Chromium browser window will open when you call `/linkedin/login`
2. **2FA/Challenges** - If LinkedIn shows security challenges, complete them manually in the browser
3. **Session persistence** - Cookies are saved, so you don't need to login every time
4. **Cookie expiration** - If cookies expire, you'll need to login again

## 🐛 Troubleshooting

### Browser doesn't open
- Make sure Playwright browsers are installed: `playwright install chromium`
- Check server logs for errors

### Login fails
- Verify credentials are correct
- Check for 2FA/security challenges in the browser window
- Try QR code login instead

### "Not logged in" error
- Call `/linkedin/login` endpoint first
- Check if cookies file exists: `linkedin_cookies.enc`
- Try logging in again

## 📝 Example: Complete Login Flow

```bash
# 1. Start server
python run.py

# 2. In another terminal, login
curl -X POST "http://localhost:8000/linkedin/login" \
  -H "Content-Type: application/json" \
  -d '{"username": "your@email.com", "password": "yourpass", "use_qr": false}'

# 3. Check status
curl http://localhost:8000/linkedin/status

# 4. Now you can use other endpoints!
curl -X POST "http://localhost:8000/linkedin/send-message" \
  -H "Content-Type: application/json" \
  -d '{"profile_url": "https://linkedin.com/in/user/", "message": "Hello!"}'
```

