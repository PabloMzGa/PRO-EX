#!/usr/bin/env python3
"""
Website Analyzer Module
======================

Analyzes individual websites for various technologies and features including:
- WebGL detection
- WordPress detection
- 3D libraries
- Contact information
- E-commerce features
- Technical details

Author: Pablo Martínez García
Date: August 2023
"""

import re
import requests
from bs4 import BeautifulSoup
from urllib.parse import urlparse
from selenium import webdriver
from typing import Dict

from .webdriver_manager import WebDriverManager


class WebsiteAnalyzer:
    """Analyzes individual websites for various technologies and features."""

    def __init__(self, driver_manager: WebDriverManager):
        self.driver_manager = driver_manager

    def detect_webgl(self, url: str, driver: webdriver.Chrome) -> bool:
        """Detect WebGL usage on a webpage."""
        try:
            driver.get(url)
            script = """
            var canvas = document.createElement('canvas');
            var gl = canvas.getContext('webgl') || canvas.getContext('experimental-webgl');
            return !!gl;
            """
            return driver.execute_script(script)
        except Exception:
            return False

    def is_wordpress_site(self, url: str) -> bool:
        """Check if a website is built with WordPress."""
        try:
            response = requests.get(url, timeout=10)
            soup = BeautifulSoup(response.text, 'html.parser')

            wp_indicators = [
                soup.find('meta', attrs={
                    'name': 'generator',
                    'content': lambda x: bool(x and 'WordPress' in x)
                }),
                '/wp-content/' in response.text,
                '/wp-includes/' in response.text
            ]
            return any(wp_indicators)
        except Exception:
            return False

    def analyze_website(self, url: str) -> Dict:
        """Perform comprehensive analysis of a single website."""
        print(f"🔍 Analyzing: {url}")

        try:
            response = requests.get(url, timeout=15)

            with self.driver_manager as driver:
                driver.get(url)
                soup = BeautifulSoup(driver.page_source, 'html.parser')
                soup_text = soup.get_text()

                # 3D Technologies Analysis
                uses_webgl = self.detect_webgl(url, driver)
                has_3d_elements = any(
                    lib.lower() in response.text.lower()
                    for lib in ["Three.js", "Babylon.js"]
                )
                libraries_3d = [
                    lib for lib in ["Three.js", "Babylon.js"]
                    if lib.lower() in response.text.lower()
                ]

                # Basic HTML elements
                has_unity = bool(soup.find_all('unity'))
                has_canvas = bool(soup.find_all('canvas'))
                canvas_count = len(soup.find_all('canvas'))
                has_iframe = bool(soup.find_all('iframe'))
                iframe_count = len(soup.find_all('iframe'))

                # Contact Information
                email_pattern = re.compile(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b')
                emails = email_pattern.findall(soup_text)[:5]  # Limit results
                has_contact_word = bool(soup.find_all(string=re.compile(r'contact|contacto', re.I)))

                # Phone numbers
                phone_pattern = re.compile(r'\+?\d{1,3}?[-.\s]?\(?\d{1,3}?\)?[-.\s]?\d{1,4}[-.\s]?\d{1,4}(?:[-.\s]?\d{1,4})?(?:[-.\s]?\d{1,4})?')
                phone_numbers_set = set(phone_pattern.findall(soup_text))
                sanitized_numbers = [
                    number.replace('-', '').replace(' ', '').replace('.', '')
                    for number in phone_numbers_set
                    if 7 <= len(number.replace('-', '').replace(' ', '').replace('.', '')) <= 15
                ][:5]  # Limit results

                # E-commerce features
                has_login_word = bool(soup.find_all(string=re.compile(r'login|iniciar sesión', re.I)))
                has_price_word = bool(soup.find_all(string=re.compile(r'price|precio', re.I)))
                currency_pattern = re.compile(r'[$€£¥₹₽]')
                currency_symbols = list(set(currency_pattern.findall(soup_text)))
                has_demo_word = bool(soup.find_all(string=re.compile(r'demo|demostración', re.I)))
                has_trial_word = bool(soup.find_all(string=re.compile(r'trial|prueba|free trial', re.I)))
                has_cart_word = bool(soup.find_all(string=re.compile(r'cart|carrito|cesta', re.I)))
                has_video = bool(soup.find_all('video')) or 'youtube.com' in response.text or 'vimeo.com' in response.text

                # Technical information
                page_language = soup.html.get('lang', 'Not found') if soup.html else 'Not found'
                is_wordpress = self.is_wordpress_site(url)
                domain_name = urlparse(url).netloc
                has_https = url.startswith('https')

                return {
                    "URL": url,
                    "Uses WebGL": uses_webgl,
                    "3D Elements present": has_3d_elements,
                    "3D Libraries used": libraries_3d,
                    "Has Unity": has_unity,
                    "Has Canvas": has_canvas,
                    "Has IFrame": has_iframe,
                    "Canvas tags count": canvas_count,
                    "IFrame tags count": iframe_count,
                    "Emails found": emails,
                    "Has Contact word": has_contact_word,
                    "Phone numbers found": sanitized_numbers,
                    "Is WordPress": is_wordpress,
                    "Domain name": domain_name,
                    "Has HTTPS": has_https,
                    "Has Login word": has_login_word,
                    "Has Price word": has_price_word,
                    "Currency symbols found": currency_symbols,
                    "Has Demo word": has_demo_word,
                    "Has Trial word": has_trial_word,
                    "Has Cart word": has_cart_word,
                    "Has video": has_video,
                    "Page language": page_language,
                }

        except Exception as e:
            print(f"❌ Error analyzing {url}: {e}")
            return {"URL": url, "Error": str(e)}
