import pandas as pd
from urllib.parse import urlparse
import re

# Domains to exclude
exclude_domains = ['facebook.com', 'instagram.com']

# Read CSV
df = pd.read_csv('links.csv')

# Function to clean domain
def get_domain(url):
    if pd.isna(url) or url.strip() == '':
        return None
    try:
        # Add scheme if missing
        if not url.startswith(('http://', 'https://')):
            url = 'http://' + url
        parsed = urlparse(url)
        domain = f"{parsed.scheme}://{parsed.netloc}".replace('www.', '')
        # Exclude social domains
        for ex in exclude_domains:
            if ex in domain:
                return None
        return domain
    except:
        return None

# Function to format UK phone numbers like '44 1670 352316'
def format_uk_phone(number):
    if pd.isna(number) or str(number).strip() == '':
        return ''
    num = str(number).replace('.0', '').replace(' ', '').replace('+', '')
    
    # Remove leading 0 if present
    if num.startswith('0'):
        num = '44' + num[1:]
    elif not num.startswith('44'):
        num = '44' + num
    
    # Format spacing
    # Split as: country code (44) + 3-4 digits + rest
    match = re.match(r'(44)(\d{3,4})(\d+)', num)
    if match:
        formatted = f"{match.group(1)} {match.group(2)} {match.group(3)}"
        return formatted
    return num

# Apply domain cleaning
df['website'] = df['website'].apply(get_domain)

# Format phone numbers (assuming column name is 'phone')
df['phone'] = df['phone'].apply(format_uk_phone)

# Drop empty websites and duplicates
df = df.dropna(subset=['website'])
df = df.drop_duplicates(subset=['website'])

# Save back to CSV
df.to_csv('links.csv', index=False)

print("Done! Domains cleaned and phone numbers formatted in UK style.")
