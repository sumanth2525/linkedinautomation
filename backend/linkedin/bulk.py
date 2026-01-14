"""
Bulk Messaging Module
Handles CSV-based bulk messaging with rate limiting
"""
import csv
import io
import asyncio
import random
from typing import List, Dict, Tuple
from backend.linkedin.message import LinkedInMessenger
from backend.linkedin.login import LinkedInLogin


class BulkMessenger:
    """Handles bulk messaging from CSV files"""
    
    def __init__(self, login_handler: LinkedInLogin):
        """
        Initialize bulk messenger
        
        Args:
            login_handler: LinkedInLogin instance with active session
        """
        self.login_handler = login_handler
        self.messenger = LinkedInMessenger(login_handler)
        self.daily_message_count = 0
        self.max_daily_messages = 50  # Conservative limit
    
    def parse_csv(self, csv_content: str) -> List[Dict[str, str]]:
        """
        Parse CSV content into list of dictionaries
        
        Args:
            csv_content: CSV file content as string
            
        Returns:
            List of dictionaries with profile_url and message keys
        """
        profiles = []
        try:
            csv_reader = csv.DictReader(io.StringIO(csv_content))
            
            for row in csv_reader:
                # Handle different column name variations
                profile_url = (
                    row.get("profile_url") or 
                    row.get("Profile URL") or 
                    row.get("url") or
                    row.get("linkedin_url")
                )
                message = (
                    row.get("message") or 
                    row.get("Message") or 
                    row.get("msg")
                )
                
                if profile_url and message:
                    profiles.append({
                        "profile_url": profile_url.strip(),
                        "message": message.strip()
                    })
            
            return profiles
            
        except Exception as e:
            raise ValueError(f"Error parsing CSV: {str(e)}")
    
    async def send_bulk_messages(
        self, 
        profiles: List[Dict[str, str]], 
        delay_min: int = 5,
        delay_max: int = 8
    ) -> Dict[str, any]:
        """
        Send messages to multiple profiles with delays
        
        Args:
            profiles: List of dicts with profile_url and message
            delay_min: Minimum delay between messages (seconds)
            delay_max: Maximum delay between messages (seconds)
            
        Returns:
            Dictionary with results summary
        """
        results = {
            "total": len(profiles),
            "success": 0,
            "failed": 0,
            "skipped": 0,
            "details": []
        }
        
        for idx, profile in enumerate(profiles, 1):
            profile_url = profile["profile_url"]
            message = profile["message"]
            
            # Check daily limit
            if self.daily_message_count >= self.max_daily_messages:
                results["skipped"] = len(profiles) - idx + 1
                results["details"].append({
                    "profile_url": profile_url,
                    "status": "skipped",
                    "reason": "Daily message limit reached"
                })
                break
            
            # Check for message limits before sending
            has_limit, limit_msg = await self.messenger.check_message_limit()
            if has_limit:
                results["skipped"] = len(profiles) - idx + 1
                results["details"].append({
                    "profile_url": profile_url,
                    "status": "skipped",
                    "reason": limit_msg
                })
                break
            
            # Send message
            success, result_msg = await self.messenger.send_message(profile_url, message)
            
            if success:
                results["success"] += 1
                self.daily_message_count += 1
            else:
                results["failed"] += 1
            
            results["details"].append({
                "profile_url": profile_url,
                "status": "success" if success else "failed",
                "message": result_msg
            })
            
            # Human-like delay between messages (except for last one)
            if idx < len(profiles):
                delay = random.uniform(delay_min, delay_max)
                await asyncio.sleep(delay)
                
                # Random scroll to simulate human behavior
                if self.login_handler.page:
                    await self.login_handler.page.evaluate(
                        f"window.scrollBy(0, {random.randint(100, 500)})"
                    )
                    await asyncio.sleep(random.uniform(0.5, 1))
        
        return results

