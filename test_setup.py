"""
Test script to verify the application setup
Run this before starting the server to check if everything is configured correctly
"""
import sys
import os

def test_imports():
    """Test if all required modules can be imported"""
    print("Testing imports...")
    try:
        from backend.main import app
        print("[OK] FastAPI app imports successfully")
        
        from backend.linkedin.login import LinkedInLogin
        print("[OK] LinkedIn login module imports successfully")
        
        from backend.linkedin.message import LinkedInMessenger
        print("[OK] LinkedIn message module imports successfully")
        
        from backend.linkedin.bulk import BulkMessenger
        print("[OK] LinkedIn bulk module imports successfully")
        
        from backend.linkedin.connect import LinkedInConnector
        print("[OK] LinkedIn connect module imports successfully")
        
        from backend.linkedin.scrape import LinkedInScraper
        print("[OK] LinkedIn scrape module imports successfully")
        
        from backend.utils.cookies import save_cookies, load_cookies
        print("[OK] Cookie utilities import successfully")
        
        return True
    except ImportError as e:
        print(f"[ERROR] Import error: {e}")
        return False

def test_dependencies():
    """Test if required packages are installed"""
    print("\nTesting dependencies...")
    required_packages = [
        "fastapi",
        "uvicorn",
        "playwright",
        "pydantic",
        "cryptography",
        "dotenv",
    ]
    
    missing = []
    for package in required_packages:
        try:
            __import__(package.replace("-", "_"))
            print(f"[OK] {package} is installed")
        except ImportError:
            print(f"[ERROR] {package} is NOT installed")
            missing.append(package)
    
    if missing:
        print(f"\n[WARNING] Missing packages: {', '.join(missing)}")
        print("Install them with: pip install -r requirements.txt")
        return False
    return True

def test_playwright():
    """Test if Playwright browsers are installed"""
    print("\nTesting Playwright...")
    try:
        from playwright.sync_api import sync_playwright
        playwright = sync_playwright().start()
        try:
            browser = playwright.chromium.launch(headless=True)
            browser.close()
            print("[OK] Playwright Chromium browser is installed")
            playwright.stop()
            return True
        except Exception as e:
            print(f"[ERROR] Playwright browser error: {e}")
            print("Install browsers with: playwright install chromium")
            playwright.stop()
            return False
    except Exception as e:
        print(f"[ERROR] Playwright error: {e}")
        print("Install browsers with: playwright install chromium")
        return False

def test_env():
    """Test if .env file exists (optional)"""
    print("\nTesting environment configuration...")
    if os.path.exists(".env"):
        print("[OK] .env file exists")
        
        # Check for encryption key
        from dotenv import load_dotenv
        load_dotenv()
        key = os.getenv("COOKIE_ENCRYPTION_KEY")
        if key:
            print("[OK] COOKIE_ENCRYPTION_KEY is set")
        else:
            print("[WARNING] COOKIE_ENCRYPTION_KEY not found in .env")
            print("   Generate one with: python -c \"from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())\"")
    else:
        print("[WARNING] .env file not found (optional, but recommended)")
        print("   Create one with: COOKIE_ENCRYPTION_KEY=your_key_here")
    return True

def main():
    """Run all tests"""
    print("=" * 50)
    print("LinkedIn Automation - Setup Verification")
    print("=" * 50)
    
    results = []
    results.append(("Imports", test_imports()))
    results.append(("Dependencies", test_dependencies()))
    results.append(("Playwright", test_playwright()))
    results.append(("Environment", test_env()))
    
    print("\n" + "=" * 50)
    print("Test Summary")
    print("=" * 50)
    
    all_passed = True
    for name, result in results:
        status = "[PASS]" if result else "[FAIL]"
        print(f"{name}: {status}")
        if not result:
            all_passed = False
    
    print("=" * 50)
    
    if all_passed:
        print("\n[SUCCESS] All tests passed! You can start the server with:")
        print("   python run.py")
        print("   or")
        print("   uvicorn backend.main:app --reload")
    else:
        print("\n[WARNING] Some tests failed. Please fix the issues above before starting the server.")
        sys.exit(1)

if __name__ == "__main__":
    main()

