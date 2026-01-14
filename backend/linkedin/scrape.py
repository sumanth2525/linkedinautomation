"""
LinkedIn Profile Scraping Module
Scrapes profile information from LinkedIn profiles
"""
import asyncio
import random
from typing import Optional, Dict, Tuple
from playwright.async_api import Page
from backend.linkedin.login import LinkedInLogin


class LinkedInScraper:
    """Handles scraping LinkedIn profile data"""
    
    def __init__(self, login_handler: LinkedInLogin):
        """
        Initialize scraper with login handler
        
        Args:
            login_handler: LinkedInLogin instance with active session
        """
        self.login_handler = login_handler
        self.page: Optional[Page] = login_handler.page
    
    async def scrape_profile(self, profile_url: str) -> Tuple[bool, Dict[str, any]]:
        """
        Scrape profile information from a LinkedIn profile
        
        Args:
            profile_url: Full LinkedIn profile URL
            
        Returns:
            Tuple of (success: bool, profile_data: dict)
        """
        try:
            if not self.page:
                return False, {"error": "No active browser session. Please login first."}
            
            # Navigate to profile
            await self.page.goto(profile_url, wait_until="networkidle")
            await asyncio.sleep(random.uniform(2, 3))  # Human-like delay
            
            profile_data = {}
            
            # Scrape name
            name_selectors = [
                'h1.text-heading-xlarge',
                'h1[data-anonymize="person-name"]',
                'h1.pv-text-details__left-panel h1',
            ]
            for selector in name_selectors:
                try:
                    name_element = await self.page.query_selector(selector)
                    if name_element:
                        profile_data["name"] = (await name_element.text_content()).strip()
                        break
                except:
                    continue
            
            # Scrape headline
            headline_selectors = [
                '.text-body-medium.break-words',
                '[data-anonymize="headline"]',
                '.pv-text-details__left-panel .text-body-medium',
            ]
            for selector in headline_selectors:
                try:
                    headline_element = await self.page.query_selector(selector)
                    if headline_element:
                        profile_data["headline"] = (await headline_element.text_content()).strip()
                        break
                except:
                    continue
            
            # Scrape location
            location_selectors = [
                '.text-body-small.inline.t-black--light.break-words',
                '[data-anonymize="location"]',
                '.pv-text-details__left-panel .text-body-small',
            ]
            for selector in location_selectors:
                try:
                    location_elements = await self.page.query_selector_all(selector)
                    for elem in location_elements:
                        text = (await elem.text_content()).strip()
                        if text and "connections" not in text.lower():
                            profile_data["location"] = text
                            break
                    if "location" in profile_data:
                        break
                except:
                    continue
            
            # Scrape company (current position)
            company_selectors = [
                '.pv-text-details__left-panel .text-body-medium',
                '[data-anonymize="company"]',
                '.experience-section .pv-entity__summary-info h3',
            ]
            for selector in company_selectors:
                try:
                    company_elements = await self.page.query_selector_all(selector)
                    for elem in company_elements:
                        text = (await elem.text_content()).strip()
                        if text and len(text) > 3:
                            profile_data["company"] = text
                            break
                    if "company" in profile_data:
                        break
                except:
                    continue
            
            # Scrape number of connections
            connections_selectors = [
                'span:has-text("connections")',
                '[data-anonymize="connections"]',
            ]
            for selector in connections_selectors:
                try:
                    conn_element = await self.page.query_selector(selector)
                    if conn_element:
                        conn_text = (await conn_element.text_content()).strip()
                        # Extract number from text like "500+ connections"
                        import re
                        numbers = re.findall(r'\d+', conn_text)
                        if numbers:
                            profile_data["connections_count"] = numbers[0]
                        break
                except:
                    continue
            
            # Scrape About section
            about_selectors = [
                '#about ~ .pvs-list__outer-container .inline-show-more-text',
                '.pv-about-section .pv-about__summary-text',
                '[data-section="summary"] .inline-show-more-text',
            ]
            for selector in about_selectors:
                try:
                    about_element = await self.page.query_selector(selector)
                    if about_element:
                        profile_data["about"] = (await about_element.text_content()).strip()
                        break
                except:
                    continue
            
            # Scrape skills
            skills = []
            skills_selectors = [
                '.pv-skill-category-entity__name-text',
                '[data-anonymize="skill"]',
                '.skills-section .pv-skill-entity__skill-name',
            ]
            for selector in skills_selectors:
                try:
                    skill_elements = await self.page.query_selector_all(selector)
                    for elem in skill_elements[:10]:  # Limit to first 10 skills
                        skill_text = (await elem.text_content()).strip()
                        if skill_text:
                            skills.append(skill_text)
                    if skills:
                        break
                except:
                    continue
            
            if skills:
                profile_data["skills"] = skills
            
            # Add profile URL
            profile_data["profile_url"] = profile_url
            
            return True, profile_data
            
        except Exception as e:
            return False, {"error": f"Error scraping profile: {str(e)}"}

