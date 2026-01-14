"""
LinkedIn Login Module
Handles login with username/password or QR code, and cookie management
"""
import asyncio
import random
from typing import Optional, Tuple
from playwright.async_api import async_playwright, Browser, BrowserContext, Page
from backend.utils.cookies import save_cookies, load_cookies


class LinkedInLogin:
    """Handles LinkedIn authentication using Playwright"""
    
    def __init__(self, headless: bool = False):
        """
        Initialize LinkedIn login handler
        
        Args:
            headless: Run browser in headless mode (LinkedIn may detect this)
        """
        self.headless = headless
        self.browser: Optional[Browser] = None
        self.context: Optional[BrowserContext] = None
        self.page: Optional[Page] = None
    
    async def init_browser(self) -> BrowserContext:
        """
        Initialize Playwright browser and context
        
        Returns:
            Browser context
        """
        playwright = await async_playwright().start()
        
        # Launch browser (use headful mode to avoid detection)
        self.browser = await playwright.chromium.launch(
            headless=self.headless,
            args=[
                "--disable-blink-features=AutomationControlled",
                "--disable-dev-shm-usage",
            ]
        )
        
        # Create context with realistic user agent
        self.context = await self.browser.new_context(
            viewport={"width": 1920, "height": 1080},
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            locale="en-US",
            timezone_id="America/New_York",
        )
        
        # Add stealth scripts to avoid detection
        await self.context.add_init_script("""
            Object.defineProperty(navigator, 'webdriver', {
                get: () => undefined
            });
        """)
        
        self.page = await self.context.new_page()
        return self.context
    
    async def login_with_credentials(self, username: str, password: str) -> Tuple[bool, str]:
        """
        Login to LinkedIn using username and password
        
        Args:
            username: LinkedIn email/username
            password: LinkedIn password
            
        Returns:
            Tuple of (success: bool, message: str)
        """
        try:
            if not self.page:
                await self.init_browser()
            
            # Navigate to LinkedIn login page
            print(f"🌐 Navigating to LinkedIn login page...")
            await self.page.goto("https://www.linkedin.com/login", wait_until="networkidle", timeout=30000)
            await asyncio.sleep(random.uniform(1, 2))  # Human-like delay
            
            # Wait for and fill in username
            print(f"📝 Filling username...")
            username_selectors = [
                'input[name="session_key"]',
                'input[id="username"]',
                'input[type="text"][autocomplete="username"]',
            ]
            username_filled = False
            for selector in username_selectors:
                try:
                    await self.page.wait_for_selector(selector, timeout=5000, state="visible")
                    await self.page.fill(selector, username)
                    username_filled = True
                    break
                except:
                    continue
            
            if not username_filled:
                return False, "Could not find username input field. LinkedIn page structure may have changed."
            
            await asyncio.sleep(random.uniform(0.5, 1))
            
            # Wait for and fill in password
            print(f"🔒 Filling password...")
            password_selectors = [
                'input[name="session_password"]',
                'input[id="password"]',
                'input[type="password"]',
            ]
            password_filled = False
            for selector in password_selectors:
                try:
                    await self.page.wait_for_selector(selector, timeout=5000, state="visible")
                    await self.page.fill(selector, password)
                    password_filled = True
                    break
                except:
                    continue
            
            if not password_filled:
                return False, "Could not find password input field. LinkedIn page structure may have changed."
            
            await asyncio.sleep(random.uniform(0.5, 1))
            
            # Click login button
            print(f"🔘 Clicking login button...")
            submit_selectors = [
                'button[type="submit"]',
                'button[data-litms-control-urn="login_submit"]',
                'input[type="submit"]',
                'button:has-text("Sign in")',
            ]
            button_clicked = False
            for selector in submit_selectors:
                try:
                    await self.page.wait_for_selector(selector, timeout=5000, state="visible")
                    await self.page.click(selector)
                    button_clicked = True
                    break
                except:
                    continue
            
            if not button_clicked:
                return False, "Could not find login button. LinkedIn page structure may have changed."
            
            # Wait for navigation/response
            print(f"⏳ Waiting for login response...")
            await asyncio.sleep(random.uniform(3, 5))
            
            # Check if login was successful
            current_url = self.page.url
            print(f"📍 Current URL after login attempt: {current_url}")
            
            # Check for 2FA or security challenge
            if "challenge" in current_url.lower() or "checkpoint" in current_url.lower():
                return False, "Security challenge detected. Please complete 2FA/verification manually in the browser window."
            
            # Check if still on login page (failed login)
            if "login" in current_url.lower():
                # Try to get error message
                error_selectors = [
                    ".alert-error",
                    ".error-for-password",
                    "[data-test-id='error']",
                    ".error",
                    "#error-for-password",
                ]
                error_text = None
                for selector in error_selectors:
                    try:
                        error_element = await self.page.query_selector(selector)
                        if error_element:
                            error_text = await error_element.text_content()
                            if error_text and error_text.strip():
                                break
                    except:
                        continue
                
                if error_text:
                    return False, f"Login failed: {error_text.strip()}"
                return False, "Login failed: Invalid credentials or account may be locked. Check the browser window for details."
            
            # Success - save cookies
            print(f"✅ Login successful! Saving cookies...")
            cookies = await self.context.cookies()
            save_cookies(cookies, encrypted=True)
            
            return True, "Login successful! Cookies saved."
            
        except Exception as e:
            error_msg = str(e) if str(e) else "Unknown error occurred"
            print(f"❌ Login error: {error_msg}")
            return False, f"Login error: {error_msg}"
    
    async def login_with_qr(self) -> Tuple[bool, str]:
        """
        Login to LinkedIn using QR code (manual process)
        
        Returns:
            Tuple of (success: bool, message: str)
        """
        try:
            if not self.page:
                await self.init_browser()
            
            # Navigate to LinkedIn login page
            await self.page.goto("https://www.linkedin.com/login", wait_until="networkidle")
            await asyncio.sleep(2)
            
            # Click QR code option if available
            qr_button = await self.page.query_selector('button[data-litms-control-urn="login_qr_control"]')
            if qr_button:
                await qr_button.click()
                await asyncio.sleep(2)
            
            # Wait for user to scan QR code (check every 2 seconds for up to 60 seconds)
            print("📱 Please scan the QR code with your LinkedIn app...")
            for _ in range(30):  # Wait up to 60 seconds
                await asyncio.sleep(2)
                current_url = self.page.url
                
                if "feed" in current_url.lower() or "linkedin.com/in/" in current_url.lower():
                    # Success - save cookies
                    cookies = await self.context.cookies()
                    save_cookies(cookies, encrypted=True)
                    return True, "QR login successful! Cookies saved."
            
            return False, "QR code login timeout. Please try again."
            
        except Exception as e:
            return False, f"QR login error: {str(e)}"
    
    async def load_session(self) -> Tuple[bool, str]:
        """
        Load saved cookies and restore session
        
        Returns:
            Tuple of (success: bool, message: str)
        """
        try:
            cookies = load_cookies(encrypted=True)
            
            if not cookies:
                return False, "No saved cookies found. Please login first."
            
            if not self.context:
                await self.init_browser()
            
            # Add cookies to context
            await self.context.add_cookies(cookies)
            
            # Navigate to LinkedIn to verify session
            await self.page.goto("https://www.linkedin.com/feed", wait_until="networkidle")
            await asyncio.sleep(2)
            
            # Check if we're logged in
            current_url = self.page.url
            if "login" in current_url.lower():
                return False, "Session expired. Please login again."
            
            return True, "Session restored successfully!"
            
        except Exception as e:
            return False, f"Error loading session: {str(e)}"
    
    async def is_logged_in(self) -> bool:
        """
        Check if currently logged in to LinkedIn
        
        Returns:
            True if logged in, False otherwise
        """
        try:
            if not self.page:
                await self.init_browser()
            
            await self.page.goto("https://www.linkedin.com/feed", wait_until="networkidle", timeout=10000)
            await asyncio.sleep(1)
            
            current_url = self.page.url
            return "login" not in current_url.lower()
            
        except Exception:
            return False
    
    async def close(self):
        """Close browser and cleanup"""
        try:
            if self.context:
                await self.context.close()
            if self.browser:
                await self.browser.close()
        except Exception as e:
            print(f"Error closing browser: {e}")

