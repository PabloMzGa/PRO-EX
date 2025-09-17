#!/usr/bin/env python3
"""
Scraping Orchestrator
====================

Main orchestrator that coordinates all scraping modules following SOLID principles.

Author: Pablo Martínez García
Date: August 2023
"""

import time
from typing import List

from .url_utils import URLUtils
from .webdriver_manager import WebDriverManager
from .google_searcher import GoogleSearcher
from .website_analyzer import WebsiteAnalyzer
from .data_exporter import DataExporter


class ScrapingOrchestrator:
    """Orchestrates different scraping workflows."""

    def __init__(self):
        self.driver_manager = WebDriverManager()
        self.google_searcher = GoogleSearcher()
        self.website_analyzer = WebsiteAnalyzer(self.driver_manager)
        self.data_exporter = DataExporter()

    def analyze_google_search(self, query: str = "Real estate developers",
                            max_pages: int = 4) -> str:
        """Complete Google search analysis workflow."""
        print(f"🚀 Starting Google search analysis for: '{query}'")

        # Step 1: Get links from Google
        ad_links, organic_links = self.google_searcher.search_google(query, max_pages)

        if not ad_links and not organic_links:
            print("❌ No links found in Google search")
            return ""

        # Step 2: Analyze all found websites
        data_list = []
        all_links = ad_links + organic_links

        print(f"🚀 Starting analysis of {len(all_links)} URLs")

        for i, url in enumerate(all_links, 1):
            cleaned_url = URLUtils.clean_url(url)
            print(f"🔍 Progress: {i}/{len(all_links)}")

            try:
                data = self.website_analyzer.analyze_website(cleaned_url)
                data["Link Type"] = "Advertisement" if url in ad_links else "Organic"
                data_list.append(data)
            except Exception as e:
                print(f"❌ Error analyzing {cleaned_url}: {e}")
                continue

            # Rate limiting
            time.sleep(2)

        # Step 3: Save results
        if data_list:
            timestamp = time.strftime("%Y%m%d_%H%M%S")
            filename = f'google_search_analysis_{timestamp}.csv'
            filepath = self.data_exporter.save_to_csv(data_list, filename)

            # Print summary
            ads_count = len([d for d in data_list if d.get("Link Type") == "Advertisement"])
            organic_count = len([d for d in data_list if d.get("Link Type") == "Organic"])
            print(f"📊 Analysis Summary:")
            print(f"   📢 Advertisement sites: {ads_count}")
            print(f"   🔍 Organic sites: {organic_count}")
            print(f"   📁 Results saved to: {filepath}")

            return filepath

        return ""

    def analyze_single_url(self, url: str) -> str:
        """Analyze a single URL and save results."""
        print(f"🚀 Starting single URL analysis")

        cleaned_url = URLUtils.clean_url(url)
        data = self.website_analyzer.analyze_website(cleaned_url)

        if data:
            return self.data_exporter.save_to_csv([data])

        return ""

    def analyze_multiple_urls(self, urls: List[str]) -> str:
        """Analyze multiple URLs and save results."""
        print(f"🚀 Starting batch analysis of {len(urls)} URLs")

        results = []
        for i, url in enumerate(urls, 1):
            print(f"Progress: {i}/{len(urls)}")
            cleaned_url = URLUtils.clean_url(url)
            data = self.website_analyzer.analyze_website(cleaned_url)
            if data:
                results.append(data)
            time.sleep(2)  # Rate limiting

        if results:
            timestamp = time.strftime("%Y%m%d_%H%M%S")
            filename = f'batch_analysis_{timestamp}.csv'
            return self.data_exporter.save_to_csv(results, filename)

        return ""
