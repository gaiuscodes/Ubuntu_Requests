#!/usr/bin/env python3
"""
Ubuntu Image Fetcher
--------------------
A mindful tool for collecting images from the web.

Principles:
- Community: Easy to use and share.
- Respect: Friendly messages for errors, never crashing the user.
- Organization: All images saved in Fetched_Images/ directory.
- Practicality: Handles duplicates, missing filenames, and non-image URLs.
"""

import os
import hashlib
import requests
from urllib.parse import urlparse, unquote
from pathlib import Path

SAVE_DIR = Path("Fetched_Images")


def create_save_dir():
    """Ensure the Fetched_Images directory exists."""
    SAVE_DIR.mkdir(parents=True, exist_ok=True)


def get_filename_from_url(url: str) -> str:
    """Extract filename or generate one using a hash of the URL."""
    parsed = urlparse(url)
    filename = os.path.basename(unquote(parsed.path))

    if not filename or "." not in filename:
        url_hash = hashlib.md5(url.encode()).hexdigest()
        filename = f"image_{url_hash}.jpg"
    return filename


def fetch_image(url: str) -> None:
    """Download and save an image from a given URL with safeguards."""
    try:
        response = requests.get(url, timeout=10, stream=True)
        response.raise_for_status()

        # Ensure it's an image
        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"✗ Skipped: URL does not point to an image → {url}")
            return

        filename = get_filename_from_url(url)
        filepath = SAVE_DIR / filename

        # Avoid duplicates
        if filepath.exists():
            print(f"✗ Skipped duplicate: {filename}")
            return

        # Save image safely to a temporary file first
        tmp_filepath = filepath.with_suffix(filepath.suffix + ".part")
        try:
            with open(tmp_filepath, "wb") as f:
                for chunk in response.iter_content(1024):
                    f.write(chunk)
            tmp_filepath.rename(filepath)
            print(f"✓ Successfully fetched: {filename}")
            print(f"✓ Image saved to {filepath}")
        except Exception as e:
            if tmp_filepath.exists():
                tmp_filepath.unlink()
            print(f"✗ Failed to fetch {filename}: {e}")
            return

    except requests.exceptions.MissingSchema:
        print(f"✗ Invalid URL format: {url}")
    except requests.exceptions.Timeout:
        print(f"✗ Timeout while fetching: {url}")
    except requests.exceptions.HTTPError as e:
        print(f"✗ HTTP error for {url}: {e}")    except Exception as e:
        print(f"✗ Unexpected error for {url}: {e}")
        import traceback
        traceback.print_exc()
        # Optionally, re-raise the exception if you want the program to stop:
        # raise

    except Exception as e:
        print(f"✗ Unexpected error for {url}: {e}")
        import traceback
        traceback.print_exc()
        # Optionally, re-raise the exception if you want the program to stop:
        # raise

   import os

    except Exception as e:
        print(f"✗ Unexpected error for {url}: {e}")


def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    url = input("Please enter the image URL: ").strip()

    if not url:
        print("✗ No URL entered. Exiting.")
        return

    create_save_dir()
    fetch_image(url)

    print("\nConnection strengthened. Community enriched.")


if __name__ == "__main__":
    main()
