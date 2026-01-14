# 🔧 Troubleshooting Login Issues

## ❌ Error: "Login error: " (Empty Error Message)

If you see a `401 Unauthorized` error with an empty message, here's how to fix it:

### Common Causes & Solutions

#### 1. **Browser Window Not Opening**
**Symptom:** Error occurs immediately, no browser window appears

**Solution:**
- Make sure Playwright browsers are installed:
  ```bash
  playwright install chromium
  ```
- Check if port 8000 is available
- Restart the server: `python run.py`

#### 2. **LinkedIn Page Elements Not Found**
**Symptom:** Error mentions "Could not find username/password input field"

**Solution:**
- LinkedIn may have updated their page structure
- **Check the browser window** - it should open automatically
- Try manual login in the browser window first
- The browser window shows what's happening

#### 3. **Invalid Credentials**
**Symptom:** Error says "Login failed: Invalid credentials"

**Solution:**
- Double-check your username and password
- Try logging in manually at linkedin.com first
- If using Apple ID relay email, make sure it's correct
- Check if your account is locked or suspended

#### 4. **2FA/Security Challenge**
**Symptom:** Error says "Security challenge detected"

**Solution:**
- **Complete the challenge manually** in the browser window
- LinkedIn may require:
  - 2FA code from your phone
  - Email verification
  - CAPTCHA
- After completing, the session will be saved automatically

#### 5. **Account Locked**
**Symptom:** Error says "account may be locked"

**Solution:**
- Check your email for LinkedIn security notifications
- Try logging in manually at linkedin.com
- Wait a few hours and try again
- Contact LinkedIn support if needed

---

## 🔍 Debugging Steps

### Step 1: Check Server Logs

When you call the login endpoint, check the terminal where `python run.py` is running. You should see:

```
🌐 Navigating to LinkedIn login page...
📝 Filling username...
🔒 Filling password...
🔘 Clicking login button...
⏳ Waiting for login response...
📍 Current URL after login attempt: https://...
```

**If you don't see these logs:**
- The browser might not be initializing
- Check if Chromium is installed: `playwright install chromium`

### Step 2: Watch the Browser Window

**Important:** A browser window should open automatically when you call `/linkedin/login`

**What to look for:**
- ✅ Browser opens → Good, automation is working
- ✅ Login page loads → Good, navigation works
- ✅ Fields are filled → Good, form filling works
- ❌ Browser doesn't open → Problem with Playwright
- ❌ Page doesn't load → Network/connectivity issue
- ❌ Fields not found → LinkedIn page structure changed

### Step 3: Try QR Code Login

If password login fails, try QR code login:

```json
{
  "username": "",
  "use_qr": true
}
```

**Steps:**
1. Browser window opens
2. QR code appears
3. Scan with LinkedIn mobile app
4. Login completes automatically

---

## 🛠️ Quick Fixes

### Fix 1: Reinstall Playwright Browsers
```bash
playwright install chromium
playwright install --force chromium
```

### Fix 2: Clear Cookies and Retry
```bash
# Delete old cookie files
del linkedin_cookies.enc
del linkedin_cookies.json

# Try login again
```

### Fix 3: Check Python/Playwright Versions
```bash
python --version  # Should be 3.10+
playwright --version
pip list | findstr playwright
```

### Fix 4: Run with More Verbose Logging
```bash
# Start server with debug logging
uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000 --log-level debug
```

---

## 📋 Manual Login Test

To verify your credentials work:

1. **Open browser manually**: Go to https://www.linkedin.com/login
2. **Enter credentials** manually
3. **Complete any 2FA/challenges**
4. **If successful** → Your credentials are correct
5. **If fails** → Fix credentials first, then try API again

---

## 🆘 Still Not Working?

### Check These:

1. **Server is running?**
   - Terminal shows: `Uvicorn running on http://0.0.0.0:8000`
   - Can access: http://localhost:8000/docs

2. **Browser opens?**
   - When calling `/linkedin/login`, browser window should appear
   - If not, Playwright issue

3. **Network connectivity?**
   - Can you access linkedin.com in regular browser?
   - Firewall blocking Playwright?

4. **LinkedIn account status?**
   - Account not suspended?
   - Can login manually?

### Get More Info:

Check server logs for detailed error messages. The improved error handling now shows:
- What step failed
- Current URL
- Specific error messages from LinkedIn

---

## ✅ Success Indicators

When login works, you'll see:

**In API Response:**
```json
{
  "status": "success",
  "message": "Login successful! Cookies saved."
}
```

**In Server Logs:**
```
✅ Login successful! Saving cookies...
✅ Saved X cookies to linkedin_cookies.enc
```

**In Browser:**
- Redirects to LinkedIn feed or profile
- No error messages
- Shows your LinkedIn account

---

## 📞 Need Help?

1. Check server terminal logs
2. Check browser window (if it opened)
3. Try manual login first
4. Check `HOW_TO_LOGIN.md` for step-by-step guide

