"""
Cookie Management Utility
Handles saving and loading LinkedIn session cookies securely
"""
import json
import os
from pathlib import Path
from typing import List, Dict, Optional
from cryptography.fernet import Fernet
from dotenv import load_dotenv

load_dotenv()

# Cookie file path
COOKIE_FILE = Path("linkedin_cookies.json")
ENCRYPTED_COOKIE_FILE = Path("linkedin_cookies.enc")

# Encryption key from environment or generate one
def get_encryption_key() -> bytes:
    """Get encryption key from environment or generate a new one"""
    key = os.getenv("COOKIE_ENCRYPTION_KEY")
    if key:
        # Ensure key is properly formatted (Fernet keys are base64-encoded, 32 bytes)
        try:
            # Try to create Fernet instance to validate key
            Fernet(key.encode())
            return key.encode()
        except Exception:
            # If key is invalid, generate a new one
            print("⚠️  Invalid encryption key format. Generating new key.")
            key = Fernet.generate_key()
            print(f"⚠️  Generated new encryption key. Add to .env: COOKIE_ENCRYPTION_KEY={key.decode()}")
            return key
    # Generate a key (in production, store this securely)
    key = Fernet.generate_key()
    print(f"⚠️  Generated new encryption key. Add to .env: COOKIE_ENCRYPTION_KEY={key.decode()}")
    return key


def save_cookies(cookies: List[Dict], encrypted: bool = True) -> bool:
    """
    Save cookies to file (optionally encrypted)
    
    Args:
        cookies: List of cookie dictionaries from Playwright
        encrypted: Whether to encrypt the cookie file
        
    Returns:
        True if successful
    """
    try:
        cookie_data = json.dumps(cookies, indent=2)
        
        if encrypted:
            # Encrypt cookies before saving
            key = get_encryption_key()
            fernet = Fernet(key)
            encrypted_data = fernet.encrypt(cookie_data.encode())
            
            with open(ENCRYPTED_COOKIE_FILE, "wb") as f:
                f.write(encrypted_data)
            print(f"✅ Saved {len(cookies)} cookies to {ENCRYPTED_COOKIE_FILE}")
        else:
            # Save unencrypted (not recommended for production)
            with open(COOKIE_FILE, "w") as f:
                f.write(cookie_data)
            print(f"✅ Saved {len(cookies)} cookies to {COOKIE_FILE}")
        
        return True
    except Exception as e:
        print(f"❌ Error saving cookies: {e}")
        return False


def load_cookies(encrypted: bool = True) -> Optional[List[Dict]]:
    """
    Load cookies from file (optionally decrypt)
    
    Args:
        encrypted: Whether the cookie file is encrypted
        
    Returns:
        List of cookie dictionaries or None if file doesn't exist
    """
    try:
        if encrypted and ENCRYPTED_COOKIE_FILE.exists():
            # Load and decrypt cookies
            with open(ENCRYPTED_COOKIE_FILE, "rb") as f:
                encrypted_data = f.read()
            
            # Check if encryption key exists
            key_env = os.getenv("COOKIE_ENCRYPTION_KEY")
            if not key_env:
                print("⚠️  No COOKIE_ENCRYPTION_KEY found. Cannot decrypt cookies.")
                return None
            
            try:
                key = get_encryption_key()
                fernet = Fernet(key)
                decrypted_data = fernet.decrypt(encrypted_data)
                cookies = json.loads(decrypted_data.decode())
                
                print(f"✅ Loaded {len(cookies)} cookies from {ENCRYPTED_COOKIE_FILE}")
                return cookies
            except Exception as decrypt_error:
                print(f"❌ Error decrypting cookies: {decrypt_error}")
                print("⚠️  Cookie file may be encrypted with a different key.")
                return None
        
        elif not encrypted and COOKIE_FILE.exists():
            # Load unencrypted cookies
            with open(COOKIE_FILE, "r") as f:
                cookies = json.load(f)
            
            print(f"✅ Loaded {len(cookies)} cookies from {COOKIE_FILE}")
            return cookies
        
        return None
    except Exception as e:
        print(f"❌ Error loading cookies: {e}")
        return None


def delete_cookies() -> bool:
    """Delete saved cookie files"""
    try:
        if COOKIE_FILE.exists():
            COOKIE_FILE.unlink()
        if ENCRYPTED_COOKIE_FILE.exists():
            ENCRYPTED_COOKIE_FILE.unlink()
        print("✅ Deleted cookie files")
        return True
    except Exception as e:
        print(f"❌ Error deleting cookies: {e}")
        return False

