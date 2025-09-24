"""
Ubuntu Image Fetcher
=====================
A mindful tool for respectfully fetching images from the web.

Ubuntu Philosophy:
- Community: Connects us to shared internet resources
- Respect: Handles errors gracefully
- Sharing: Organizes fetched images
- Practicality: Provides real-world utility

"A person is a person through other persons."
"""

import requests
import os
import hashlib
from urllib.parse import urlparse


def get_filename_from_url(url):
    """Extract filename from URL or generate one if not available."""
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)
    if not filename:
        filename = "downloaded_image.jpg"
    return filename


def is_duplicate(content, directory="Fetched_Images"):
    """Check if the downloaded file already exists by comparing hashes."""
    new_hash = hashlib.md5(content).hexdigest()
    for existing_file in os.listdir(directory):
        existing_path = os.path.join(directory, existing_file)
        with open(existing_path, "rb") as f:
            existing_hash = hashlib.md5(f.read()).hexdigest()
            if new_hash == existing_hash:
                return True
    return False


def fetch_image(url, directory="Fetched_Images"):
    """Download an image from a URL with safety checks."""
    try:
        # Fetch the image with headers
        headers = {"User-Agent": "UbuntuFetcher/1.0 (+https://ubuntu.com)"}
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()  # Ensure status is 200 OK

        # Content-Type check to ensure it's an image
        if "image" not in response.headers.get("Content-Type", ""):
            print(f"✗ Skipped (not an image): {url}")
            return

        # Create directory if it doesn't exist
        os.makedirs(directory, exist_ok=True)

        # Check for duplicate image
        if is_duplicate(response.content, directory):
            print(f"⚠ Duplicate skipped: {url}")
            return

        # Save file
        filename = get_filename_from_url(url)
        filepath = os.path.join(directory, filename)

        with open(filepath, "wb") as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ Unexpected error: {e}")


def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    # Allow multiple URLs
    urls = input("Please enter one or more image URLs (separated by spaces): ").split()

    for url in urls:
        fetch_image(url)

    print("\nConnection strengthened. Community enriched.")


if __name__ == "__main__":
    main()
