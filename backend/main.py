"""
FastAPI Main Application
LinkedIn Automation API endpoints
"""
import os
from contextlib import asynccontextmanager
from typing import Optional
from fastapi import FastAPI, HTTPException, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, HttpUrl
from dotenv import load_dotenv
import asyncio

from backend.linkedin.login import LinkedInLogin
from backend.linkedin.message import LinkedInMessenger
from backend.linkedin.bulk import BulkMessenger
from backend.linkedin.connect import LinkedInConnector
from backend.linkedin.scrape import LinkedInScraper

load_dotenv()

# Global login handler instance
login_handler: Optional[LinkedInLogin] = None


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Handle startup and shutdown events"""
    # Startup
    import logging
    logger = logging.getLogger(__name__)
    logger.info("🚀 Application startup - Initializing LinkedIn login handler...")
    
    global login_handler
    login_handler = LinkedInLogin(headless=False)
    logger.info("✅ LinkedIn login handler initialized")
    logger.info("📝 Note: Browser will open when you login via /linkedin/login endpoint")
    
    yield
    
    # Shutdown
    logger.info("🛑 Application shutdown - Closing browser...")
    if login_handler:
        await login_handler.close()
    logger.info("✅ Browser closed successfully")


app = FastAPI(
    title="LinkedIn Automation API",
    description="Automate LinkedIn messaging, connections, and scraping",
    version="1.0.0",
    lifespan=lifespan
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Pydantic models for request validation
class LoginRequest(BaseModel):
    username: str
    password: Optional[str] = None
    use_qr: bool = False


class SendMessageRequest(BaseModel):
    profile_url: HttpUrl
    message: str


class SendConnectionRequest(BaseModel):
    profile_url: HttpUrl
    custom_note: Optional[str] = ""


class ScrapeProfileRequest(BaseModel):
    profile_url: HttpUrl


async def ensure_logged_in() -> LinkedInLogin:
    """Ensure user is logged in before operations"""
    global login_handler
    
    if not login_handler:
        login_handler = LinkedInLogin(headless=False)
        await login_handler.init_browser()
    
    # Check if already logged in
    is_logged_in = await login_handler.is_logged_in()
    
    if not is_logged_in:
        # Try to load saved session
        success, msg = await login_handler.load_session()
        if not success:
            raise HTTPException(
                status_code=401,
                detail="Not logged in. Please login first using /linkedin/login endpoint."
            )
    
    return login_handler


@app.post("/linkedin/login")
async def login(request: LoginRequest):
    """
    Login to LinkedIn
    
    Options:
    - Username/password login
    - QR code login (set use_qr=True)
    """
    global login_handler
    
    try:
        if not login_handler:
            login_handler = LinkedInLogin(headless=False)
            await login_handler.init_browser()
        
        if request.use_qr:
            success, message = await login_handler.login_with_qr()
        elif request.password:
            success, message = await login_handler.login_with_credentials(
                request.username,
                request.password
            )
        else:
            raise HTTPException(
                status_code=400,
                detail="Either password or use_qr must be provided"
            )
        
        if success:
            return {"status": "success", "message": message}
        else:
            # Provide more detailed error message
            error_detail = message if message else "Login failed. Check browser window for details."
            raise HTTPException(status_code=401, detail=error_detail)
            
    except HTTPException:
        raise
    except Exception as e:
        error_msg = str(e) if str(e) else "Unknown error occurred during login"
        raise HTTPException(status_code=500, detail=f"Login error: {error_msg}")


@app.post("/linkedin/send-message")
async def send_message(request: SendMessageRequest):
    """
    Send a message to a LinkedIn profile
    
    Requires: profile_url and message text
    """
    try:
        handler = await ensure_logged_in()
        messenger = LinkedInMessenger(handler)
        
        success, message = await messenger.send_message(
            str(request.profile_url),
            request.message
        )
        
        if success:
            return {"status": "success", "message": message}
        else:
            raise HTTPException(status_code=400, detail=message)
            
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error: {str(e)}")


@app.post("/linkedin/bulk-send")
async def bulk_send(file: UploadFile = File(...)):
    """
    Bulk send messages from CSV file
    
    CSV format:
    profile_url,message
    https://linkedin.com/in/user1/,Hello
    https://linkedin.com/in/user2/,Hi there
    """
    try:
        handler = await ensure_logged_in()
        bulk_messenger = BulkMessenger(handler)
        
        # Read CSV content
        csv_content = await file.read()
        csv_content_str = csv_content.decode("utf-8")
        
        # Parse CSV
        profiles = bulk_messenger.parse_csv(csv_content_str)
        
        if not profiles:
            raise HTTPException(status_code=400, detail="No valid profiles found in CSV")
        
        # Send bulk messages
        results = await bulk_messenger.send_bulk_messages(profiles)
        
        return {
            "status": "completed",
            "results": results
        }
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error: {str(e)}")


@app.post("/linkedin/send-connection")
async def send_connection(request: SendConnectionRequest):
    """
    Send a connection request to a LinkedIn profile
    
    Optional: Include custom note
    """
    try:
        handler = await ensure_logged_in()
        connector = LinkedInConnector(handler)
        
        success, message = await connector.send_connection_request(
            str(request.profile_url),
            request.custom_note or ""
        )
        
        if success:
            return {"status": "success", "message": message}
        else:
            raise HTTPException(status_code=400, detail=message)
            
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error: {str(e)}")


@app.post("/linkedin/scrape-profile")
async def scrape_profile(request: ScrapeProfileRequest):
    """
    Scrape profile information from a LinkedIn profile
    
    Returns: name, headline, company, location, about, connections_count, skills
    """
    try:
        handler = await ensure_logged_in()
        scraper = LinkedInScraper(handler)
        
        success, profile_data = await scraper.scrape_profile(str(request.profile_url))
        
        if success:
            return {"status": "success", "data": profile_data}
        else:
            raise HTTPException(status_code=400, detail=profile_data.get("error", "Unknown error"))
            
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error: {str(e)}")


@app.get("/linkedin/status")
async def get_status():
    """Check login status"""
    try:
        handler = await ensure_logged_in()
        is_logged_in = await handler.is_logged_in()
        
        return {
            "logged_in": is_logged_in,
            "status": "active" if is_logged_in else "inactive"
        }
    except:
        return {"logged_in": False, "status": "inactive"}


@app.get("/")
async def root():
    """API root endpoint"""
    return {
        "message": "LinkedIn Automation API",
        "version": "1.0.0",
        "endpoints": {
            "login": "POST /linkedin/login",
            "send_message": "POST /linkedin/send-message",
            "bulk_send": "POST /linkedin/bulk-send",
            "send_connection": "POST /linkedin/send-connection",
            "scrape_profile": "POST /linkedin/scrape-profile",
            "status": "GET /linkedin/status",
        }
    }

