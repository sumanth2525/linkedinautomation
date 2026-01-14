# 🎯 FIRST STEPS - Get Started Now!

## ✅ Step 1: Verify Setup (Quick Check)

Run this command to check if everything is ready:

```bash
python test_setup.py
```

If all tests pass ✅, skip to **Step 2**.

If tests fail ❌, install missing dependencies:
```bash
pip install -r requirements.txt
playwright install chromium
```

---

## 🔑 Step 2: Create .env File (Required)

**Generate encryption key:**
```bash
python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"
```

**Copy the output** (it looks like: `gAAAAABl...`)

**Create `.env` file** in the project root with this content:
```
COOKIE_ENCRYPTION_KEY=paste_your_generated_key_here
```

**Windows PowerShell:**
```powershell
# Generate key and save to .env
python -c "from cryptography.fernet import Fernet; key = Fernet.generate_key().decode(); f = open('.env', 'w'); f.write(f'COOKIE_ENCRYPTION_KEY={key}'); f.close(); print('✅ .env file created!')"
```

---

## 🚀 Step 3: Start the Server

```bash
python run.py
```

**You should see:**
```
============================================================
🚀 Starting LinkedIn Automation API Server
============================================================
📍 Server will be available at: http://localhost:8000
📚 API Documentation: http://localhost:8000/docs
============================================================

INFO: Uvicorn running on http://0.0.0.0:8000
```

**✅ Server is running!** Keep this terminal open.

---

## 🌐 Step 4: Open API Documentation

Open your browser and go to:
**http://localhost:8000/docs**

You'll see the interactive API documentation (Swagger UI).

---

## 🔐 Step 5: Login to LinkedIn

1. In the Swagger UI, find **`POST /linkedin/login`**
2. Click **"Try it out"**
3. Enter your credentials:
```json
{
  "username": "your_email@example.com",
  "password": "your_password",
  "use_qr": false
}
```
4. Click **"Execute"**
5. **Browser window opens** → Complete LinkedIn login
6. **Success!** Cookies are saved automatically

---

## ✅ Step 6: Verify Login

1. Find **`GET /linkedin/status`** in Swagger UI
2. Click **"Try it out"** → **"Execute"**
3. Should show: `{"logged_in": true, "status": "active"}`

---

## 🎉 You're Ready!

Now you can use:
- **Send messages** → `POST /linkedin/send-message`
- **Bulk messaging** → `POST /linkedin/bulk-send`
- **Connection requests** → `POST /linkedin/send-connection`
- **Scrape profiles** → `POST /linkedin/scrape-profile`

---

## 📋 Quick Command Summary

```bash
# 1. Check setup
python test_setup.py

# 2. Create .env (if not exists)
python -c "from cryptography.fernet import Fernet; key = Fernet.generate_key().decode(); f = open('.env', 'w'); f.write(f'COOKIE_ENCRYPTION_KEY={key}'); f.close(); print('✅ .env created!')"

# 3. Start server
python run.py

# 4. Open browser → http://localhost:8000/docs

# 5. Login via Swagger UI
```

---

## ⚠️ Troubleshooting

**"Module not found"** → Run: `pip install -r requirements.txt`

**"Port already in use"** → Change port in `run.py` or kill process on port 8000

**"Browser doesn't open"** → Run: `playwright install chromium`

**Need help?** Check `README.md` or `HOW_TO_LOGIN.md`

