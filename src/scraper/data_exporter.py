#!/usr/bin/env python3
"""
Data Exporter Module
===================

Handles data export operations, primarily CSV file generation with timestamps.

Author: Pablo Martínez García
Date: August 2023
"""

import os
import time
import csv
from typing import List, Dict, Optional


class DataExporter:
    """Handles data export operations."""

    def __init__(self, output_dir: str = "./output"):
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)

    def save_to_csv(self, data_list: List[Dict], filename: Optional[str] = None) -> str:
        """Save analysis results to CSV file."""
        if not data_list:
            print("❌ No data to save")
            return ""

        if not filename:
            timestamp = time.strftime("%Y%m%d_%H%M%S")
            filename = f'website_analysis_{timestamp}.csv'

        filepath = os.path.join(self.output_dir, filename)
        headers = list(data_list[0].keys())

        try:
            with open(filepath, mode='w', newline='', encoding='utf-8') as file:
                writer = csv.DictWriter(file, fieldnames=headers)
                writer.writeheader()
                writer.writerows(data_list)
            print(f"✅ Results saved to: {filepath}")
            return filepath
        except Exception as e:
            print(f"❌ Error saving CSV: {e}")
            return ""
