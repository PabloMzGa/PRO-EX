# PRO-EX: Web Scraping Framework (Legacy)

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Selenium](https://img.shields.io/badge/Selenium-4.15+-orange.svg)](https://pypi.org/project/selenium/)
[![License](https://img.shields.io/badge/License-Educational-yellow.svg)](#license)

## ⚠️ Legacy Status (2025)

**This project represents web scraping techniques from 2023 - now LEGACY due to modern anti-bot measures.**

- 📚 **Educational purposes** - Learning web scraping architecture
- 🎯 **Portfolio demonstration** - Modular design patterns
- 📖 **Historical reference** - Evolution of web scraping techniques

## 🚀 Overview & Architecture

PRO-EX demonstrates modular web scraping architecture with 6 specialized modules:

```
src/scraper/
├── orchestrator.py        # Workflow coordination
├── google_searcher.py     # Search operations (LEGACY)
├── website_analyzer.py    # Content analysis & extraction
├── data_exporter.py       # CSV export
├── url_utils.py          # URL utilities
└── webdriver_manager.py   # WebDriver management
```

**Original Capabilities (2023):** Google search extraction, ad/organic classification, CSV export
**Current Status (2025):** Educational/portfolio use only due to CAPTCHA and bot detection

## 🛠️ Installation & Setup

```bash
# Clone and setup
git clone <repository-url> && cd PRO-EX
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
```

**Requirements:** Python 3.8+, Chrome browser, ChromeDriver

### 🚗 ChromeDriver Setup

The scraper requires ChromeDriver to control the Chrome browser. Follow these steps:

#### Option 1: Automatic Installation (Recommended)
```bash
# Install using webdriver-manager (if not already in requirements.txt)
pip install webdriver-manager
```

#### Option 2: Manual Installation
1. **Check your Chrome version:**
   - Go to `chrome://version/` in your browser
   - Note the version number (e.g., 118.0.5993.88)

2. **Download ChromeDriver:**
   - Visit: https://chromedriver.chromium.org/downloads
   - Download the version matching your Chrome version
   - For Linux: Download `chromedriver-linux64.zip`

3. **Install ChromeDriver:**
   ```bash
   # Linux/macOS
   sudo mv chromedriver /usr/local/bin/
   sudo chmod +x /usr/local/bin/chromedriver

   # Or place in project drivers/ folder (already included)
   unzip chromedriver-linux64.zip -d drivers/
   ```

4. **Verify installation:**
   ```bash
   chromedriver --version
   ```


## ⚙️ Usage: 3 Analysis Modes

Edit `src/main.py` to switch between modes by commenting/uncommenting lines:

```python
# MODE 1: Google Search (Default - Line 22)
scraper.analyze_google_search("web developers Madrid", max_pages=1)

# MODE 2: Single URL (Uncomment line 25)
# scraper.analyze_single_url("https://www.example.com/")

# MODE 3: Multiple URLs (Uncomment lines 27-33)
# urls = ["https://wordpress.org/", "https://shopify.com/"]
# scraper.analyze_multiple_urls(urls)
```

**Run:** `python run.py` or `python -m src.main`

## 📊 CSV Data Output

Results are saved to `output/` folder with 20+ fields including:

**Technical:** WebGL usage, Canvas/IFrame counts, 3D libraries, WordPress detection
**Contact:** Emails, phone numbers, contact pages
**E-commerce:** Pricing, cart, login, currencies ($€£), demo/trial offers
**Meta:** Domain, HTTPS, language, link type (Ad/Organic)

```csv
URL,Uses WebGL,Is WordPress,Has HTTPS,Emails found,Currency symbols found
https://threejs.org,True,False,True,"['info@three.js']","['$']"
```

**Files:** `website_analysis_TIMESTAMP.csv`, `google_search_analysis_TIMESTAMP.csv`, `batch_analysis_TIMESTAMP.csv`

## 📝 License

Educational and portfolio use only. **Pablo Martínez García** - Portfolio demonstration project.

---

