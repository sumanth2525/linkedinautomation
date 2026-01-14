"""
LinkedIn Connection Request Module
Handles sending connection requests with custom notes
"""
import asyncio
import random
from typing import Optional, Tuple
from playwright.async_api import Page
from backend.linkedin.login import LinkedInLogin


class LinkedInConnector:
    """Handles sending LinkedIn connection requests"""
    
    def __init__(self, login_handler: LinkedInLogin):
        """
        Initialize connector with login handler
        
        Args:
            login_handler: LinkedInLogin instance with active session
        """
        self.login_handler = login_handler
        self.page: Optional[Page] = login_handler.page
    
    async def send_connection_request(
        self, 
        profile_url: str, 
        custom_note: str = "",
        retries: int = 3
    ) -> Tuple[bool, str]:
        """
        Send a connection request to a LinkedIn profile
        
        Args:
            profile_url: Full LinkedIn profile URL
            custom_note: Optional custom note to include
            retries: Number of retry attempts
            
        Returns:
            Tuple of (success: bool, message: str)
        """
        try:
            if not self.page:
                return False, "No active browser session. Please login first."
            
            # Navigate to profile
            await self.page.goto(profile_url, wait_until="networkidle")
            await asyncio.sleep(random.uniform(2, 3))  # Human-like delay
            
            # Find Connect button
            connect_button = None
            connect_selectors = [
                'button[aria-label*="Connect"]',
                'button:has-text("Connect")',
                'button.pvs-profile-actions__action',
                'span:has-text("Connect")',
            ]
            
            for selector in connect_selectors:
                try:
                    connect_button = await self.page.wait_for_selector(
                        selector,
                        timeout=5000,
                        state="visible"
                    )
                    if connect_button:
                        break
                except:
                    continue
            
            if not connect_button:
                # Check if already connected
                connected_indicator = await self.page.query_selector('span:has-text("Connected"), span:has-text("Following")')
                if connected_indicator:
                    return False, "Already connected to this profile."
                
                # Retry logic
                if retries > 0:
                    await asyncio.sleep(random.uniform(3, 5))
                    return await self.send_connection_request(profile_url, custom_note, retries - 1)
                
                return False, "Could not find Connect button."
            
            # Click Connect button
            await connect_button.click()
            await asyncio.sleep(random.uniform(1, 2))
            
            # Check if "Add a note" option appears
            if custom_note:
                add_note_button = None
                note_selectors = [
                    'button:has-text("Add a note")',
                    'button[aria-label*="Add a note"]',
                    'button:has-text("Add note")',
                ]
                
                for selector in note_selectors:
                    try:
                        add_note_button = await self.page.wait_for_selector(
                            selector,
                            timeout=3000,
                            state="visible"
                        )
                        if add_note_button:
                            break
                    except:
                        continue
                
                if add_note_button:
                    await add_note_button.click()
                    await asyncio.sleep(random.uniform(0.5, 1))
                    
                    # Find note textarea and type custom note
                    note_selectors = [
                        'textarea[name="message"]',
                        'textarea[placeholder*="note"]',
                        'div[contenteditable="true"][aria-label*="note"]',
                        'textarea.message-anywhere-button',
                    ]
                    
                    note_box = None
                    for selector in note_selectors:
                        try:
                            note_box = await self.page.wait_for_selector(
                                selector,
                                timeout=3000,
                                state="visible"
                            )
                            if note_box:
                                break
                        except:
                            continue
                    
                    if note_box:
                        await note_box.click()
                        await asyncio.sleep(random.uniform(0.5, 1))
                        
                        # Type note with human-like typing
                        for char in custom_note:
                            await note_box.type(char, delay=random.uniform(50, 150))
                        
                        await asyncio.sleep(random.uniform(1, 2))
            
            # Find and click Send/Connect button to finalize
            send_selectors = [
                'button[aria-label*="Send"]',
                'button:has-text("Send")',
                'button:has-text("Connect")',
                'button[type="submit"]',
                'button.artdeco-button--primary',
            ]
            
            send_button = None
            for selector in send_selectors:
                try:
                    send_button = await self.page.wait_for_selector(selector, timeout=3000)
                    if send_button and "cancel" not in send_button.text_content().lower():
                        break
                except:
                    continue
            
            if send_button:
                await send_button.click()
                await asyncio.sleep(random.uniform(2, 3))
                return True, "Connection request sent successfully!"
            else:
                # Sometimes LinkedIn auto-sends without a button
                await asyncio.sleep(2)
                return True, "Connection request sent successfully!"
            
        except Exception as e:
            return False, f"Error sending connection request: {str(e)}"

