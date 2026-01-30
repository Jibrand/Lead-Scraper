import csv
import time
import re
import requests
from playwright.sync_api import sync_playwright

INPUT_CSV = "mapscraper.csv"

HEADERS = ["name", "website", "email", "phone", "mapscraper_url"]

def extract_email_from_website(url):
    if not url:
        return ""
    try:
        r = requests.get(
            url,
            timeout=10,
            headers={"User-Agent": "Mozilla/5.0"}
        )
        emails = set(re.findall(
            r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}",
            r.text
        ))
        return ", ".join(emails)
    except Exception:
        return ""

def scrape_maps_data(page, url):
    page.goto(url, timeout=60000)
    page.wait_for_selector("h1", timeout=20000)

    name = page.locator("h1").inner_text()

    website = ""
    phone = ""

    # ✅ WEBSITE (anchor tag, not button)
    website_links = page.locator('a[href^="http"]')
    for i in range(website_links.count()):
        href = website_links.nth(i).get_attribute("href") or ""
        if "google.com" not in href:
            website = href
            break

    # ✅ PHONE (still via aria-label)
    buttons = page.locator("button")
    for i in range(buttons.count()):
        label = buttons.nth(i).get_attribute("aria-label") or ""
        if "Phone" in label or "Call" in label:
            phone = (
                label.replace("Phone: ", "")
                     .replace("Call ", "")
                     .strip()
            )
            break

    return name, website, phone

# Read CSV
with open(INPUT_CSV, newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()

    for idx, row in enumerate(rows):
        # Skip already-scraped rows
        if row["name"] and row["phone"]:
            continue

        url = row["mapscraper_url"]
        print(f"[{idx+1}/{len(rows)}] Scraping: {url}")

        try:
            name, website, phone = scrape_maps_data(page, url)
            email = extract_email_from_website(website)

            row["name"] = name
            row["website"] = website
            row["phone"] = phone
            row["email"] = email

        except Exception as e:
            print("  ❌ Failed:", e)

        # 🔥 WRITE AFTER EACH ITERATION
        with open(INPUT_CSV, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=HEADERS)
            writer.writeheader()
            writer.writerows(rows)

        time.sleep(3)  # polite delay (important)

    browser.close()

print("✅ Done")
