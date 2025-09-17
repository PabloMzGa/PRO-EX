#!/usr/bin/env python3
"""
WebDriver Manager
==================

Simple Chrome WebDriver management with timeout

Author: Pablo Martínez García
Date: August 2023
"""

import os
import signal
from contextlib import contextmanager
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options


class WebDriverTimeout(Exception):
    """Exception for WebDriver timeouts"""
    pass


@contextmanager
def timeout_context(seconds):
    """Context manager for timeout functionality"""
    def handler(signum, frame):
        raise WebDriverTimeout(f"Timeout after {seconds}s")

    old = signal.signal(signal.SIGALRM, handler)
    signal.alarm(seconds)
    try:
        yield
    finally:
        signal.alarm(0)
        signal.signal(signal.SIGALRM, old)


class WebDriverManager:
    """Simple Chrome WebDriver manager with timeout"""

    def __init__(self, timeout_seconds=30):
        self.driver = None
        self.timeout_seconds = timeout_seconds

    def setup_driver(self):
        """Setup Chrome WebDriver with timeout"""
        print("🚗 Setting up Chrome WebDriver...")

        options = Options()
        options.add_argument('--headless')
        options.add_argument('--no-sandbox')
        options.add_argument('--disable-dev-shm-usage')

        # Find chromedriver
        drivers_dir = os.path.join(os.path.dirname(__file__), '../../../drivers')
        possible_paths = [
            'chromedriver-linux64/chromedriver',
            'chromedriver-win64/chromedriver.exe'
        ]

        chromedriver_path = None
        for path in possible_paths:
            full_path = os.path.join(drivers_dir, path)
            if os.path.isfile(full_path):
                chromedriver_path = full_path
                break

        if not chromedriver_path:
            raise FileNotFoundError("ChromeDriver not found!")

        try:
            with timeout_context(self.timeout_seconds):
                service = Service(executable_path=chromedriver_path)
                self.driver = webdriver.Chrome(service=service, options=options)
            print("✅ WebDriver ready")
            return self.driver
        except WebDriverTimeout:
            raise WebDriverTimeout(f"WebDriver timeout after {self.timeout_seconds}s")

    def teardown_driver(self):
        """Close WebDriver"""
        if self.driver:
            self.driver.quit()
            self.driver = None

    def __enter__(self):
        return self.setup_driver()

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.teardown_driver()
