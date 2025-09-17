#!/usr/bin/env python3
"""
Google Searcher Module - LEGACY
===============================

IMPORTANT: This module represents web scraping techniques from 2023.
As of 2025, Google has implemented advanced anti-bot measures including:
- Mandatory JavaScript rendering
- reCAPTCHA challenges
- Sophisticated bot detection

This code is kept for educational purposes and portfolio demonstration.
For production use, consider Google Custom Search API or alternative search engines.

Author: Pablo Martínez García
Date: August 2023
"""

import time
import requests
from bs4 import BeautifulSoup
from urllib.parse import urlparse
from typing import List, Tuple

from .url_utils import URLUtils


class GoogleSearcher:
    """
    LEGACY: Google search operations - Historical implementation from 2023.

    Current Status (2025): Non-functional due to Google's anti-bot measures.
    Google now requires JavaScript rendering and shows reCAPTCHA challenges
    for automated requests.

    Educational Value:
    - Demonstrates web scraping architecture
    - Shows BeautifulSoup usage patterns
    - HTTP headers and session management
    - URL parsing and domain filtering

    Production Alternative: Use Google Custom Search API
    """

    def __init__(self):
        # Headers that worked in 2023 - now insufficient
        self.headers = {
            "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/118.0.0.0 Safari/537.36",
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
            "Accept-Language": "en-US,en;q=0.9,es;q=0.8",
            "Accept-Encoding": "gzip, deflate, br",
            "DNT": "1",
            "Connection": "keep-alive",
        }

    def search_google(self, query: str, max_pages: int = 4) -> Tuple[List[str], List[str]]:
        """
        LEGACY: Perform Google search - Returns empty lists due to 2025 restrictions.

        Args:
            query: Search terms
            max_pages: Number of pages to scrape (historical)

        Returns:
            Tuple of (ad_links, organic_links) - Both empty in 2025

        Note: This method demonstrates the historical approach but will return
        empty results due to Google's modern anti-bot protections.
        """
        print(f"🔎 LEGACY: Attempting Google search for: '{query}'")
        print(f"⚠️  Warning: This is legacy code from 2023. Google now blocks automated requests.")

        all_ad_links = []
        all_organic_links = []
        url_base = 'https://www.google.com/search'

        for page_num in range(1, min(max_pages, 2) + 1):  # Limit attempts
            print(f"📄 Attempting legacy scrape page {page_num} (expected to fail)")

            ad_links, organic_links = self._extract_links_legacy(url_base, page_num, query)
            all_ad_links.extend(ad_links)
            all_organic_links.extend(organic_links)

            # Rate limiting (still good practice)
            if page_num < max_pages:
                time.sleep(2)

        print(f"📊 LEGACY RESULT: {len(all_ad_links)} ads, {len(all_organic_links)} organic")
        print(f"💡 For working search: Use Google Custom Search API")
        return all_ad_links, all_organic_links

    def _extract_links_legacy(self, url_base: str, page_number: int, query: str) -> Tuple[List[str], List[str]]:
        """Legacy link extraction - demonstrates 2023 approach."""
        start = (page_number - 1) * 10
        full_url = f"{url_base}?q={query}&start={start}"

        try:
            with requests.Session() as session:
                response = session.get(full_url, headers=self.headers, timeout=10)

                # Check for common 2025 blocks
                if response.status_code != 200:
                    print(f"❌ HTTP {response.status_code} - Request blocked")
                    return [], []

                if "captcha" in response.text.lower():
                    print(f"🚫 CAPTCHA challenge detected")
                    return [], []

                if "unusual traffic" in response.text.lower():
                    print(f"🚫 Unusual traffic message detected")
                    return [], []

                soup = BeautifulSoup(response.text, 'html.parser')

                # Count total links (diagnostic)
                all_links = soup.find_all('a', href=True)
                print(f"🔗 Total links found: {len(all_links)} (should be ~100+ for real results)")

                if len(all_links) < 10:
                    print(f"⚠️  Suspiciously few links - likely blocked/redirected")
                    return [], []

                # Historical selectors (educational)
                organic_selectors = [
                    'a[jsname="UWckNb"]',     # 2023-2024 selector
                    'h3.LC20lb a',            # Title links
                    '.g .yuRUbf a',           # Result container links
                ]

                ad_links = []
                organic_links = []
                seen_domains = set()

                for selector in organic_selectors:
                    links = soup.select(selector)
                    print(f"  📊 '{selector}': {len(links)} links")

                    for link in links:
                        href = link.get('href')
                        if href and isinstance(href, str):
                            clean_url = self._clean_url(href)
                            if clean_url and self._is_valid_domain(clean_url, seen_domains):
                                organic_links.append(clean_url)
                                print(f"  ✓ Found: {clean_url}")

                return ad_links, organic_links

        except requests.RequestException as e:
            print(f"❌ Network error: {e}")
            return [], []
        except Exception as e:
            print(f"❌ Parsing error: {e}")
            return [], []

    def _clean_url(self, href: str) -> str:
        """Clean Google redirect URLs - educational demonstration."""
        if href.startswith('/url?q='):
            import urllib.parse
            try:
                parsed = urllib.parse.parse_qs(href[7:])
                if 'q' in parsed:
                    return parsed['q'][0]
            except:
                pass
        return href if href.startswith('http') else ""

    def _is_valid_domain(self, url: str, seen_domains: set) -> bool:
        """Domain validation - avoid duplicates and Google internal links."""
        try:
            domain = urlparse(url).netloc
            if any(blocked in domain for blocked in ['google.com', 'google.es', 'googleusercontent']):
                return False
            if domain in seen_domains:
                return False
            seen_domains.add(domain)
            return True
        except:
            return False
