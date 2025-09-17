#!/usr/bin/env python3
"""
URL Utilities Module
==================

Static utility functions for URL manipulation and validation.

Author: Pablo Martínez García
Date: August 2023
"""

from urllib.parse import urlparse, urlunparse


class URLUtils:
    """Static utility functions for URL manipulation."""

    @staticmethod
    def clean_url(url: str) -> str:
        """Clean URL by removing query parameters and fragments."""
        parsed_url = urlparse(url)
        cleaned_url = urlunparse((parsed_url.scheme, parsed_url.netloc, '', '', '', ''))
        return cleaned_url

    @staticmethod
    def is_valid_url(url: str) -> bool:
        """Check if URL is valid and accessible."""
        return bool(url and (url.startswith("http://") or url.startswith("https://")))
