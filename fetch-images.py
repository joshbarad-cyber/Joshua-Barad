#!/usr/bin/env python3
"""
Barad Interiors - Image Fetcher
Run this on your local machine (not inside Claude Code).
It pulls images from your Squarespace site and saves them to an /images folder.

Usage:
    python3 fetch-images.py
"""

import urllib.request
import json
import os
import re
from urllib.parse import urlparse

PAGES = [
    "https://www.baradinteriors.com/?format=json",
    "https://www.baradinteriors.com/portfolio?format=json",
    "https://www.baradinteriors.com/about?format=json",
    "https://www.baradinteriors.com/services?format=json",
]

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

OUTPUT_DIR = "images"
os.makedirs(OUTPUT_DIR, exist_ok=True)

found_urls = set()

def find_image_urls(obj):
    """Recursively walk JSON and collect image URLs."""
    if isinstance(obj, dict):
        for key, val in obj.items():
            if key in ("assetUrl", "imageUrl", "url", "src", "mediaUrl") and isinstance(val, str):
                if any(ext in val for ext in [".jpg", ".jpeg", ".png", ".webp", ".gif"]):
                    found_urls.add(val.split("?")[0])  # strip query params
            find_image_urls(val)
    elif isinstance(obj, list):
        for item in obj:
            find_image_urls(item)

print("Fetching page JSON from Squarespace...\n")

for url in PAGES:
    try:
        req = urllib.request.Request(url, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            before = len(found_urls)
            find_image_urls(data)
            after = len(found_urls)
            print(f"  {url.split('?')[0]}: found {after - before} new images")
    except Exception as e:
        print(f"  Could not fetch {url}: {e}")

print(f"\nTotal images found: {len(found_urls)}")
print("Downloading...\n")

downloaded = []
for i, img_url in enumerate(sorted(found_urls), 1):
    try:
        parsed = urlparse(img_url)
        filename = os.path.basename(parsed.path)
        # Ensure unique filenames
        dest = os.path.join(OUTPUT_DIR, filename)
        if os.path.exists(dest):
            name, ext = os.path.splitext(filename)
            dest = os.path.join(OUTPUT_DIR, f"{name}_{i}{ext}")

        req = urllib.request.Request(img_url, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=15) as resp:
            with open(dest, "wb") as f:
                f.write(resp.read())
        print(f"  [{i}/{len(found_urls)}] {filename}")
        downloaded.append(dest)
    except Exception as e:
        print(f"  [{i}/{len(found_urls)}] FAILED: {img_url} — {e}")

print(f"\nDone. {len(downloaded)} images saved to /{OUTPUT_DIR}/")
print("\nPaste these filenames back to Claude Code to wire them into the website.")
for f in downloaded:
    print(f"  {f}")
