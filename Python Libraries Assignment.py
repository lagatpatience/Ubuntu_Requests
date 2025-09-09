import os
import requests
from urllib.parse import urlparse
from pathlib import Path

# Constants
SAVE_DIR = "Fetched_Images"

def get_filename_from_url(url, content_type=None):
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)

    if not filename or '.' not in filename:
        # If URL does not contain a filename, generate one
        extension = content_type.split('/')[-1] if content_type else 'jpg'
        filename = f"image_{hash(url)}.{extension}"

    return "".join(c for c in filename if c.isalnum() or c in (' ', '.', '_')).rstrip()

def download_image(url):
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        # Check content type
        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"Skipped (Not an image): {url}")
            return

        # Extract or generate filename
        filename = get_filename_from_url(url, content_type)

        # Ensure save directory exists
        os.makedirs(SAVE_DIR, exist_ok=True)

        # Save image in binary mode
        save_path = os.path.join(SAVE_DIR, filename)
        with open(save_path, 'wb') as f:
            f.write(response.content)

        print(f"Downloaded: {save_path}")

    except requests.exceptions.HTTPError as e:
        print(f"HTTP Error: {e} | URL: {url}")
    except requests.exceptions.RequestException as e:
        print(f"Request Error: {e} | URL: {url}")
    except Exception as e:
        print(f"Unexpected Error: {e} | URL: {url}")

def main():
    # Input: comma-separated URLs
    urls = input("Enter image URLs (comma-separated): ").split(',')
    urls = [url.strip() for url in urls if url.strip()]

    if not urls:
        print("No URLs provided.")
        return

    for url in urls:
        download_image(url)

if __name__ == "__main__":
    main()