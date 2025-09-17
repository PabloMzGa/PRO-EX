#!/usr/bin/env python3
"""
Main Entry Point
================

Main entry point for the Advanced Web Scraper.

Author: Pablo Martínez García
Date: August 2023
"""

from .scraper.orchestrator import ScrapingOrchestrator


def main():
    """Main execution function with modular architecture."""
    scraper = ScrapingOrchestrator()

    print("🕷️  PRO-EX Web Scrapper")
    print("=" * 60)

    # OPTION 1: Google Search Analysis
    scraper.analyze_google_search("web developers Madrid", max_pages=1)

    # OPTION 2: Single URL Analysis
    #scraper.analyze_single_url("https://www.example.com/")

    # OPTION 3: Multiple URLs Analysis
    # urls = [
    #     "https://www.wordpress.org/",
    #     "https://www.shopify.com/",
    #     "https://threejs.org/"
    # ]
    # scraper.analyze_multiple_urls(urls)

    print("\n🎯 Analysis modes available:")
    print("   🔍 Google Search: analyze_google_search(query, max_pages)")
    print("   🌐 Single URL: analyze_single_url(url)")
    print("   📚 Multiple URLs: analyze_multiple_urls(urls)")


if __name__ == "__main__":
    main()
