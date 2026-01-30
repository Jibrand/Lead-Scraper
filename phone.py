import re
from distro import name
import requests
import pandas as pd
import time
from urllib.parse import urljoin, urlparse
from bs4 import BeautifulSoup
from rich.console import Console

console = Console()

EMAIL_REGEX = re.compile(
    r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
)

PHONE_REGEX = re.compile(
    r"(?:(?:\+44\s?|\b0)(?:\d[\d\s().-]{8,13}\d))"
)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
}

SKIP_DOMAINS = ["instagram.com", "facebook.com", "youtube.com", "tiktok.com"]


def is_skippable(url):
    return any(domain in url for domain in SKIP_DOMAINS)


def fetch(url):
    try:
        r = requests.get(url, headers=HEADERS, timeout=10)
        return r.text if r.status_code == 200 else ""
    except:
        return ""


def extract_emails(text):
    return list(set(EMAIL_REGEX.findall(text)))


def extract_phones(text):
    matches = PHONE_REGEX.findall(text)
    phones = set()

    for phone in matches:
        # Remove spaces, dots, brackets, hyphens
        num = re.sub(r"[^\d]", "", phone)

        # Normalize UK number
        if num.startswith("0"):
            num = "44" + num[1:]
        elif not num.startswith("44"):
            num = "44" + num

        # Format nicely: 44 XXXX XXXXXX
        if len(num) >= 11:
            formatted = f"{num[:2]} {num[2:6]} {num[6:]}"
            phones.add(formatted)

    return list(phones)

def extract_name(html):
    """Extract website/company name from HTML"""
    if not html:
        return ""
    soup = BeautifulSoup(html, "html.parser")

    # Try <title> first
    title = soup.title.string.strip() if soup.title else ""
    if title:
        # Clean title (remove | or - site suffix)
        title = re.split(r"[|-]", title)[0].strip()
        return title

    # Fallback: try first <h1>
    h1 = soup.find("h1")
    if h1 and h1.get_text():
        return h1.get_text().strip()

    return ""


def crawl_for_contact(base_url, max_pages=10):
    """Crawl internal pages to find emails, phones, and name."""
    visited = set()
    to_visit = [base_url]

    company_name = ""
    found_emails = []
    found_phones = []

    while to_visit and len(visited) < max_pages:
        url = to_visit.pop(0)
        if url in visited:
            continue
        visited.add(url)

        html = fetch(url)
        if not html:
            continue

        # Extract name once from homepage
        if not company_name:
            company_name = extract_name(html)

        # Extract emails/phones
        emails = extract_emails(html)
        phones = extract_phones(html)

        # Record first found email/phone
        if emails and not found_emails:
            found_emails = emails[:1]
        if phones and not found_phones:
            found_phones = phones[:1]

        # Extract internal links
        soup = BeautifulSoup(html, "html.parser")
        for a in soup.find_all("a", href=True):
            link = urljoin(base_url, a["href"])
            if urlparse(link).netloc == urlparse(base_url).netloc:
                if link not in visited and link not in to_visit:
                    to_visit.append(link)

        # Stop early if we already have emails and phones
        if found_emails and found_phones:
            break

    return company_name, found_emails, found_phones

def run():
    df = pd.read_csv("links.csv", dtype=str)  # force all columns as string

    # Ensure columns exist and are strings
    for col in ["name", "email", "phone"]:
        if col not in df.columns:
            df[col] = ""
        else:
            df[col] = df[col].astype(str)

    for i, row in df.iterrows():
        url = str(row["website"])

        # Skip empty or invalid URLs
        if pd.isna(url) or url.strip() == "" or not url.startswith("http"):
            console.print(f"[yellow]Skipping invalid website:[/yellow] {url}")
            continue

        if is_skippable(url):
            console.print(f"[yellow]Skipping social link:[/yellow] {url}")
            continue

        console.print(f"[cyan]Scraping:[/cyan] {url}")

        # Crawl for name, email, phone
        name, emails, phones = crawl_for_contact(url)

        # Update dataframe
        df.at[i, "name"] = name if name else ""
        df.at[i, "email"] = emails[0] if emails else ""
        df.at[i, "phone"] = phones[0] if phones else ""

        # Save after each scrape
        df.to_csv("links.csv", index=False)

        # Console output
        if name:
            console.print(f"[blue]Name:[/blue] {name}")
        if emails:
            console.print(f"[green]Email:[/green] {emails[0]}")
        else:
            console.print(f"[red]Email not found[/red]")
        if phones:
            console.print(f"[green]Phone:[/green] {phones[0]}")
        else:
            console.print(f"[red]Phone not found[/red]")

        time.sleep(0.5)  # polite delay

    console.print("[bold green]DONE — names, emails, phones saved to links.csv[/bold green]")


if __name__ == "__main__":
    run()
