# Web Scraping & Data Processing Toolkit

A complete Python toolkit for scraping business data (names, emails, phone numbers, websites) from Google Maps and websites, cleaning data, and exporting structured CSV files.

---

## 📋 Table of Contents

1. [Project Overview](#project-overview)
2. [Files & Descriptions](#files--descriptions)
3. [CSV Files Reference](#csv-files-reference)
4. [Installation & Setup](#installation--setup)
5. [Functions Reference](#functions-reference)
6. [How to Use (Step-by-Step)](#how-to-use-step-by-step)
7. [API & External Tools](#api--external-tools)
8. [Troubleshooting](#troubleshooting)

---

## 🎯 Project Overview

This toolkit helps you:
- ✅ Scrape business data from Google Maps
- ✅ Extract emails and phone numbers from websites
- ✅ Clean and normalize phone numbers to UK format
- ✅ Parse and validate website URLs
- ✅ Generate structured CSV files with contact information

**Use Cases:**
- Lead generation for B2B outreach
- Building company contact databases
- Market research data collection
- Email/phone list creation

---

## 📁 Files & Descriptions

### 1. **mapScraper.py** - Google Maps Data Scraper
**Purpose:** Scrapes business data directly from Google Maps URLs using Playwright browser automation.

**Key Features:**
- Extracts business name, website, phone number from Google Maps
- Finds email addresses from business websites
- Saves data progressively to CSV
- Handles timeouts and errors gracefully

**Input Required:** 
- `mapscraper.csv` with a `mapscraper_url` column containing Google Maps links

**Output:** 
- Updates `mapscraper.csv` with columns: `name`, `website`, `email`, `phone`

---

### 2. **phone.py** - Contact Information Extractor
**Purpose:** Crawls websites to extract business names, emails, and phone numbers.

**Key Features:**
- Crawls website internal pages (up to 10 pages max)
- Extracts phone numbers in UK format
- Extracts emails from contact pages
- Extracts company name from HTML title or H1 tags
- Skips social media links automatically
- Updates CSV with each website processed

**Input Required:** 
- `links.csv` with a `website` column

**Output:** 
- Updates `links.csv` with columns: `name`, `email`, `phone`

---

### 3. **scrpaer.py** - Email-Only Extractor
**Purpose:** Lightweight script that extracts ONLY emails from websites.

**Key Features:**
- Faster than phone.py (no phone extraction)
- Checks common contact pages: `/contact`, `/contact-us`, `/about`, `/about-us`
- Saves emails progressively to CSV
- Skips social media links

**Input Required:** 
- `links.csv` with a `website` column

**Output:** 
- Updates `links.csv` with `email` column

---

### 4. **LinkParser.py** - Data Cleaning & Normalization
**Purpose:** Cleans and standardizes URLs and phone numbers.

**Key Features:**
- Removes social media domains (Facebook, Instagram)
- Normalizes URLs to proper format
- Removes `www.` from domains
- Converts UK phone numbers to standardized format (e.g., "44 1670 352316")
- Removes duplicate websites
- Removes empty/invalid entries

**Input Required:** 
- `links.csv` with `website` and `phone` columns

**Output:** 
- Updated `links.csv` with cleaned data

---

## 📊 CSV Files Reference

### **links.csv**
Main working file for email/phone extraction.

**Columns:**
| Column | Description | Example |
|--------|-------------|---------|
| `name` | Company/business name | "Skin Aesthetics Trusted Leaders" |
| `website` | Business website URL | "https://cardiffcosmeticclinic.com" |
| `email` | Contact email address | "enquiries@cardiffcosmeticclinic.com" |
| `phone` | Phone number in UK format | "44 9775 122875" |
| `name1` | Additional name field (optional) | "" |

**Status:** 
- Rows with empty `name`, `email`, or `phone` = not yet scraped
- Rows with all data filled = complete

---

### **mapscraper.csv**
Input file for Google Maps scraping.

**Columns:**
| Column | Description | Example |
|--------|-------------|---------|
| `mapscraper_url` | Google Maps business link (REQUIRED) | "https://maps.google.com/maps?..." |
| `name` | Business name (filled by scraper) | "Ever Clinic" |
| `website` | Business website (filled by scraper) | "https://everclinic.co.uk/" |
| `email` | Contact email (filled by scraper) | "bookings@everclinic.co.uk" |
| `phone` | Phone number (filled by scraper) | "+44 141 237 2292" |

**How to Populate:**
1. Open Google Maps
2. Search for businesses in your target area
3. Copy the URL from the address bar for each business
4. Paste into the `mapscraper_url` column

---

## 🔧 Installation & Setup

### Prerequisites
- Python 3.8+
- pip (Python package manager)

### Step 1: Install Required Packages

```bash
pip install pandas requests playwright beautifulsoup4 rich
```

### Step 2: Install Playwright Browser

```bash
playwright install chromium
```

### Step 3: Verify Installation

```bash
python -c "import pandas, requests, playwright, bs4, rich; print('All packages installed successfully!')"
```

### Optional: Create Virtual Environment (Recommended)

```bash
python -m venv venv
venv\Scripts\activate  # On Windows
# or
source venv/bin/activate  # On Mac/Linux

pip install pandas requests playwright beautifulsoup4 rich
playwright install chromium
```

---

## 🔍 Functions Reference

### **mapScraper.py Functions**

#### `extract_email_from_website(url)`
**Purpose:** Extract email addresses from a website
**Parameters:**
- `url` (str): Website URL to scan

**Returns:** 
- Comma-separated string of emails, or empty string if none found

**Example:**
```python
emails = extract_email_from_website("https://example.com")
# Returns: "info@example.com, contact@example.com"
```

---

#### `scrape_maps_data(page, url)`
**Purpose:** Scrape business data from a Google Maps page
**Parameters:**
- `page`: Playwright page object (browser instance)
- `url` (str): Google Maps business URL

**Returns:** 
- Tuple: `(name, website, phone)`
  - `name` (str): Business name from H1 heading
  - `website` (str): Website URL extracted from page
  - `phone` (str): Phone number extracted from buttons

**Example:**
```python
name, website, phone = scrape_maps_data(page, "https://maps.google.com/...")
# Returns: ("Ever Clinic", "https://everclinic.co.uk/", "+44 141 237 2292")
```

---

### **phone.py Functions**

#### `extract_name(html)`
**Purpose:** Extract business/company name from HTML content
**Parameters:**
- `html` (str): HTML content of webpage

**Returns:** 
- Company name extracted from `<title>` tag or first `<h1>` tag

**Example:**
```python
html = "<title>My Company | Services</title>"
name = extract_name(html)
# Returns: "My Company"
```

---

#### `extract_emails(text)`
**Purpose:** Find all email addresses in text
**Parameters:**
- `text` (str): Text to search for emails

**Returns:** 
- List of unique email addresses found

**Example:**
```python
emails = extract_emails("Contact us at info@example.com or sales@example.com")
# Returns: ["info@example.com", "sales@example.com"]
```

---

#### `extract_phones(text)`
**Purpose:** Find and format UK phone numbers
**Parameters:**
- `text` (str): Text containing phone numbers

**Returns:** 
- List of formatted UK phone numbers (format: "44 XXXX XXXXXX")

**Example:**
```python
phones = extract_phones("Call us on 01670 352316 or +44 1670 352316")
# Returns: ["44 1670 352316"]
```

---

#### `crawl_for_contact(base_url, max_pages=10)`
**Purpose:** Crawl internal website pages to find contact information
**Parameters:**
- `base_url` (str): Starting website URL
- `max_pages` (int): Maximum pages to crawl (default: 10)

**Returns:** 
- Tuple: `(company_name, emails_list, phones_list)`

**Example:**
```python
name, emails, phones = crawl_for_contact("https://example.com")
# Returns: ("Example Corp", ["info@example.com"], ["44 1234 567890"])
```

---

#### `run()`
**Purpose:** Main execution function - processes all websites in links.csv
**Parameters:** None
**Returns:** None

**What it does:**
1. Reads `links.csv`
2. Iterates through each website
3. Crawls for name, email, phone
4. Updates CSV with findings
5. Saves after each website

---

### **scrpaer.py Functions**

#### `fetch(url)`
**Purpose:** Download HTML content from a URL
**Parameters:**
- `url` (str): Website URL

**Returns:** 
- HTML content as string, or empty string if failed

**Example:**
```python
html = fetch("https://example.com")
# Returns: "<!DOCTYPE html>..."
```

---

#### `crawl_for_email(base_url)`
**Purpose:** Find email address by checking main page + common contact pages
**Parameters:**
- `base_url` (str): Website URL to search

**Returns:** 
- Email address (str), or empty string if not found

**Checks these pages:**
- Homepage
- `/contact`
- `/contact-us`
- `/about`
- `/about-us`

**Example:**
```python
email = crawl_for_email("https://example.com")
# Returns: "info@example.com"
```

---

#### `run()`
**Purpose:** Main execution - extracts emails from all websites in links.csv
**Parameters:** None
**Returns:** None

---

### **LinkParser.py Functions**

#### `get_domain(url)`
**Purpose:** Clean and normalize website URLs
**Parameters:**
- `url` (str): Website URL to clean

**Returns:** 
- Cleaned URL with format: "https://domain.com", or None if excluded

**Cleaning steps:**
1. Adds "http://" if no scheme provided
2. Removes "www." from domain
3. Excludes social media (Facebook, Instagram)
4. Returns None if excluded

**Example:**
```python
domain = get_domain("www.example.com")
# Returns: "https://example.com"

domain = get_domain("facebook.com/page")
# Returns: None (filtered out)
```

---

#### `format_uk_phone(number)`
**Purpose:** Standardize UK phone numbers to "44 XXXX XXXXXX" format
**Parameters:**
- `number` (str/int): Phone number to format

**Returns:** 
- Formatted phone number, or empty string if invalid

**Conversion rules:**
- `01670352316` → `44 1670 352316`
- `+441670352316` → `44 1670 352316`
- `441670352316` → `44 1670 352316`
- Leading 0 is replaced with 44

**Example:**
```python
formatted = format_uk_phone("01670 352316")
# Returns: "44 1670 352316"

formatted = format_uk_phone("+44 1670 352316")
# Returns: "44 1670 352316"
```

---

## 📖 How to Use (Step-by-Step)

### **Workflow 1: Scraping from Google Maps**

**Step 1:** Prepare your Google Maps URLs
```
1. Go to https://maps.google.com
2. Search for businesses you want (e.g., "clinics in London")
3. Click on each business
4. Copy the URL from address bar
5. Create/open mapscraper.csv
6. Paste URLs into mapscraper_url column
```

**Step 2:** Run the Google Maps scraper
```bash
python mapScraper.py
```

**Expected Output:**
```
[1/50] Scraping: https://maps.google.com/maps?cid=...
  ✅ Found: Ever Clinic
  ✅ Website: https://everclinic.co.uk/
  ✅ Phone: +44 141 237 2292
  ✅ Email: bookings@everclinic.co.uk
...
✅ Done
```

**Step 3:** Check mapscraper.csv for results

---

### **Workflow 2: Extract Emails from Website URLs**

**Step 1:** Prepare links.csv with websites
```
Columns needed: website
Example:
website
https://example.com
https://another-company.com
```

**Step 2:** Run email scraper (fast)
```bash
python scrpaer.py
```

**Expected Output:**
```
[cyan]Scraping:[/cyan] https://example.com
[green]Found email:[/green] info@example.com
...
DONE — emails appended to links.csv
```

**Step 3:** Check links.csv for results

---

### **Workflow 3: Extract Names, Emails & Phones**

**Step 1:** Prepare links.csv with websites (same as Workflow 2)

**Step 2:** Run comprehensive crawler
```bash
python phone.py
```

**Expected Output:**
```
[cyan]Scraping:[/cyan] https://example.com
[blue]Name:[/blue] Example Corporation
[green]Email:[/green] info@example.com
[green]Phone:[/green] 44 1234 567890
...
DONE — names, emails, phones saved to links.csv
```

**Step 3:** Check links.csv for results

---

### **Workflow 4: Clean & Normalize Data**

**Prerequisites:** links.csv with `website` and `phone` columns

**Step 1:** Run LinkParser
```bash
python LinkParser.py
```

**What it does:**
- Removes social media domains
- Normalizes URLs
- Formats phone numbers to UK standard
- Removes duplicates
- Removes empty rows

**Expected Output:**
```
Done! Domains cleaned and phone numbers formatted in UK style.
```

**Step 2:** Check links.csv - data is now cleaned!

---

### **Complete Data Pipeline (All Steps)**

```bash
# Step 1: Scrape from Google Maps
python mapScraper.py

# Step 2: Extract all contact info (names, emails, phones)
python phone.py

# Step 3: Clean and normalize data
python LinkParser.py

# Step 4: Your data is ready! Open links.csv
```

---

## 🌐 API & External Tools

### **1. Google Maps (No API Key Needed)**
- **How Used:** mapScraper.py uses Playwright to browse Google Maps
- **Limitations:** 
  - Requires valid Google Maps URLs
  - Browser automation may be slow
  - Polite delays (3 seconds) to avoid blocking

**Getting Google Maps URLs:**
```
1. Go to https://maps.google.com
2. Search for business
3. Click on business
4. Copy URL from address bar
```

---

### **2. Requests Library (HTTP Client)**
- **How Used:** Fetching website HTML content
- **No API Key Required**
- **Features:**
  - Handles redirects
  - Custom User-Agent headers
  - 10-second timeout

**Used in:** phone.py, scrpaer.py, mapScraper.py

---

### **3. BeautifulSoup (HTML Parser)**
- **How Used:** Parsing HTML to extract data
- **No API Key Required**
- **Features:**
  - Extracts text from HTML tags
  - Finds internal links for crawling

**Used in:** phone.py

---

### **4. Playwright (Browser Automation)**
- **How Used:** Automates Google Maps browsing
- **Installation:** `playwright install chromium`
- **Features:**
  - Headless browser (no window)
  - Waits for dynamic content
  - Extracts from buttons and links

**Used in:** mapScraper.py

---

### **5. Pandas (Data Processing)**
- **How Used:** Reading/writing CSV files
- **No API Key Required**
- **Features:**
  - CSV reading and writing
  - Data type handling
  - Automatic encoding detection

**Used in:** All scripts

---

### **6. Rich (Terminal Output)**
- **How Used:** Colored console output
- **No API Key Required**
- **Colors Used:**
  - `[cyan]` = Information
  - `[green]` = Success
  - `[red]` = Error
  - `[yellow]` = Warning
  - `[blue]` = Data
  - `[bold green]` = Completion

**Used in:** phone.py, scrpaer.py

---

## ⚙️ Advanced Configuration

### **Skip Domains (Social Media)**
These domains are automatically skipped:
```python
SKIP_DOMAINS = ["instagram.com", "facebook.com", "youtube.com", "tiktok.com"]
```

**To add more:**
Edit the script and modify the list. Example:
```python
SKIP_DOMAINS = ["instagram.com", "facebook.com", "youtube.com", "tiktok.com", "linkedin.com"]
```

---

### **Timeout Settings**
- **Website fetch timeout:** 10 seconds (requests)
- **Playwright timeout:** 60 seconds (maps scraper)
- **Page load wait:** 20 seconds (maps scraper)

**To modify:** Edit the timeout values in each script

---

### **Max Crawl Pages**
Default: 10 pages maximum per website
```python
crawl_for_contact(base_url, max_pages=10)
```

**To increase:** Change the number (be patient - more pages = longer time)

---

## 🐛 Troubleshooting

### **Problem: "ModuleNotFoundError: No module named 'pandas'"**
**Solution:**
```bash
pip install pandas requests playwright beautifulsoup4 rich
```

---

### **Problem: Playwright not installed**
**Solution:**
```bash
pip install playwright
playwright install chromium
```

---

### **Problem: CSV file shows "encoding error"**
**Solution:** 
- Ensure file is saved as UTF-8
- Try opening with Excel (File → Open → CSV → UTF-8)

---

### **Problem: Script runs but finds no emails/phones**
**Possible Causes:**
1. Website doesn't have public contact info
2. Website blocks automated scraping
3. Contact info is in JavaScript (not loaded)
4. Timeout too short

**Solutions:**
- Increase timeout values
- Check if website loads in normal browser
- Try with `--headless=False` in Playwright to see browser

---

### **Problem: Getting blocked/rate limited**
**Solution:**
- Increase `time.sleep()` delays in scripts
- Scrape fewer websites per session
- Use different IP/VPN for large scale scraping

---

### **Problem: Phone numbers not extracting**
**Possible Causes:**
1. Phone is in image, not text
2. Unusual phone format
3. Phone is in JavaScript

**Solution:**
- Manually add phone numbers
- Modify regex pattern in phone.py

---

## 📊 Expected Output Examples

### **links.csv (Complete)**
```
name,website,email,phone,name1
Skin Aesthetics,https://cardiffcosmeticclinic.com,enquiries@cardiffcosmeticclinic.com,44 9775 122875,
Doctor Led Clinic,https://thebeautydoctors.co.uk,info@thebeautydoctors.co.uk,44 7787 643629,
```

### **mapscraper.csv (Complete)**
```
name,website,email,phone,mapscraper_url
Ever Clinic,https://everclinic.co.uk/,bookings@everclinic.co.uk,+44 141 237 2292,https://maps.google.com/...
Luxe Skin,https://luxeskin.co.uk/,info@luxeskin.co.uk,+44 141 573 1473,https://maps.google.com/...
```

---

## 🚀 Performance Tips

1. **Run scripts overnight** for large datasets (100+ websites)
2. **Use scrpaer.py first** if you only need emails (faster)
3. **Monitor CSV growth** - scripts auto-save, so you can interrupt and resume
4. **Batch processing** - split large lists into smaller files
5. **Check robots.txt** - some websites may not allow scraping

---

## 📝 Common Commands Reference

```bash
# Install all packages
pip install pandas requests playwright beautifulsoup4 rich

# Install Playwright browser
playwright install chromium

# Run email scraper only
python scrpaer.py

# Run comprehensive scraper (name, email, phone)
python phone.py

# Run Google Maps scraper
python mapScraper.py

# Clean and normalize data
python LinkParser.py

# View CSV data
type links.csv  # Windows
cat links.csv   # Mac/Linux
```

---

## 📞 CSV Column Reference Quick Guide

| File | Column | Required | Auto-filled | Example |
|------|--------|----------|-------------|---------|
| links.csv | website | ✅ | ❌ | https://example.com |
| links.csv | name | ❌ | ✅ | Company Name |
| links.csv | email | ❌ | ✅ | info@example.com |
| links.csv | phone | ❌ | ✅ | 44 1234 567890 |
| mapscraper.csv | mapscraper_url | ✅ | ❌ | https://maps.google.com/... |
| mapscraper.csv | name | ❌ | ✅ | Company Name |
| mapscraper.csv | website | ❌ | ✅ | https://example.com |
| mapscraper.csv | email | ❌ | ✅ | info@example.com |
| mapscraper.csv | phone | ❌ | ✅ | +44 1234 567890 |

---

## ✅ Checklist Before Running

- [ ] Python 3.8+ installed (`python --version`)
- [ ] All packages installed (`pip install pandas requests playwright beautifulsoup4 rich`)
- [ ] Playwright browser installed (`playwright install chromium`)
- [ ] CSV file exists with required columns
- [ ] URLs are valid and start with http:// or https://
- [ ] CSV is not open in Excel (will cause write errors)

---

## 📞 Data Flow Diagram

```
Google Maps URLs
       ↓
  mapScraper.py  → mapscraper.csv (name, website, email, phone)
       ↓
    Export to links.csv (add website column)
       ↓
    phone.py  → links.csv (add name, email, phone)
    OR
    scrpaer.py → links.csv (add email only)
       ↓
    LinkParser.py → links.csv (cleaned and normalized)
       ↓
   FINAL DATA ✅
```

---

## 🎓 Learning Resources

- **Pandas Documentation:** https://pandas.pydata.org/docs/
- **BeautifulSoup Guide:** https://www.crummy.com/software/BeautifulSoup/bs4/doc/
- **Playwright Documentation:** https://playwright.dev/python/
- **Regex Patterns:** https://regex101.com/
- **CSV Format:** RFC 4180 Standard

---

**Last Updated:** January 31, 2026  
**Toolkit Version:** 1.0  
**Status:** Production Ready ✅

