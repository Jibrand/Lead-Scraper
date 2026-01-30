import re
import requests
import pandas as pd
import time
from urllib.parse import urljoin, urlparse
from rich.console import Console

console = Console()

EMAIL_REGEX = re.compile(
    r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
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
    except Exception:
        return ""


def extract_emails(text):
    return list(set(EMAIL_REGEX.findall(text)))


def crawl_for_email(base_url):
    html = fetch(base_url)
    emails = extract_emails(html)

    if emails:
        return emails[0]

    # try common contact pages
    for path in ["/contact", "/contact-us", "/about", "/about-us"]:
        contact_url = urljoin(base_url, path)
        html = fetch(contact_url)
        emails = extract_emails(html)
        if emails:
            return emails[0]

    return ""


def run():
    df = pd.read_csv("links.csv")

    if "email" not in df.columns:
        df["email"] = ""

    for i, row in df.iterrows():
        url = str(row["website"])

        if row["email"] and not pd.isna(row["email"]):
            continue

        if is_skippable(url):
            console.print(f"[yellow]Skipping social link:[/yellow] {url}")
            continue

        console.print(f"[cyan]Scraping:[/cyan] {url}")

        email = crawl_for_email(url)

        if email:
            console.print(f"[green]Found email:[/green] {email}")
            df.at[i, "email"] = email
        else:
            console.print(f"[red]No email found[/red]")

        # Save after EACH site (append-safe)
        df.to_csv("links.csv", index=False)

        time.sleep(0.5)  # very fast but polite

    console.print("[bold green]DONE — emails appended to links.csv[/bold green]")


if __name__ == "__main__":
    run()
