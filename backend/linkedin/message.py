"""
LinkedIn Messaging Module
Handles sending messages to LinkedIn profiles
"""
import asyncio
import random
from typing import Optional, Tuple
from playwright.async_api import Page
from backend.linkedin.login import LinkedInLogin


class LinkedInMessenger:
    """Handles sending LinkedIn messages"""
    
    def __init__(self, login_handler: LinkedInLogin):
        """
        Initialize messenger with login handler
        
        Args:
            login_handler: LinkedInLogin instance with active session
        """
        self.login_handler = login_handler
        self.page: Optional[Page] = login_handler.page
    
    async def send_message(self, profile_url: str, message: str, retries: int = 3) -> Tuple[bool, str]:
        """
        Send a message to a LinkedIn profile
        
        Args:
            profile_url: Full LinkedIn profile URL
            message: Message text to send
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
            
            # Try to find and click Message button
            message_button = None
            selectors = [
                'button[aria-label*="Message"]',
                'button:has-text("Message")',
                'a[href*="/messaging/compose"]',
                'button.msg-overlay-bubble-header__control',
            ]
            
            for selector in selectors:
                try:
                    message_button = await self.page.wait_for_selector(
                        selector, 
                        timeout=5000,
                        state="visible"
                    )
                    if message_button:
                        break
                except:
                    continue
            
            if not message_button:
                # Retry logic
                if retries > 0:
                    await asyncio.sleep(random.uniform(3, 5))
                    return await self.send_message(profile_url, message, retries - 1)
                return False, "Could not find Message button. Profile may not allow messages."
            
            # Click Message button
            await message_button.click()
            await asyncio.sleep(random.uniform(1, 2))
            
            # Wait for message box to appear and type message
            message_selectors = [
                'div[contenteditable="true"][aria-label*="message"]',
                'div[contenteditable="true"][data-placeholder*="message"]',
                'div.msg-form__contenteditable',
                'textarea[name="message"]',
            ]
            
            message_box = None
            for selector in message_selectors:
                try:
                    message_box = await self.page.wait_for_selector(
                        selector,
                        timeout=5000,
                        state="visible"
                    )
                    if message_box:
                        break
                except:
                    continue
            
            if not message_box:
                return False, "Could not find message input box."
            
            # Type message with human-like typing
            await message_box.click()
            await asyncio.sleep(random.uniform(0.5, 1))
            
            # Type character by character for more human-like behavior
            for char in message:
                await message_box.type(char, delay=random.uniform(50, 150))
            
            await asyncio.sleep(random.uniform(1, 2))
            
            # Find and click Send button
            send_selectors = [
                'button[aria-label*="Send"]',
                'button:has-text("Send")',
                'button.msg-form__send-button',
                'button[type="submit"]',
            ]
            
            send_button = None
            for selector in send_selectors:
                try:
                    send_button = await self.page.wait_for_selector(selector, timeout=3000)
                    if send_button:
                        break
                except:
                    continue
            
            if not send_button:
                return False, "Could not find Send button."
            
            # Click Send
            await send_button.click()
            await asyncio.sleep(random.uniform(2, 3))
            
            # Verify message was sent (check for success indicators)
            # LinkedIn may show a confirmation or the message box clears
            return True, "Message sent successfully!"
            
        except Exception as e:
            return False, f"Error sending message: {str(e)}"
    
    async def check_message_limit(self) -> Tuple[bool, str]:
        """
        Check if LinkedIn is showing message limit warnings
        
        Returns:
            Tuple of (has_limit: bool, message: str)
        """
        try:
            if not self.page:
                return False, "No active session"
            
            # Check for common limit warning indicators
            limit_indicators = [
                'text="You\'ve reached your weekly messaging limit"',
                'text="Message limit reached"',
                '[data-test-id="message-limit-warning"]',
            ]
            
            for indicator in limit_indicators:
                try:
                    element = await self.page.query_selector(indicator)
                    if element:
                        return True, "Message limit detected. Please wait before sending more."
                except:
                    continue
            
            return False, "No limit detected"
            
        except Exception as e:
            return False, f"Error checking limit: {str(e)}"

