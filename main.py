#!/usr/bin/env python3
"""
Screenshotter - A Python project for taking screenshots and web scraping
"""

import requests
import xml.etree.ElementTree as ET
import urllib.parse
from playwright.sync_api import sync_playwright
import os
from pathlib import Path


def take_screenshot(url: str, output_path: str = "screenshot.png", width: int = 1920, height: int = 1080):
    """
    Take a screenshot of a webpage using Playwright
    
    Args:
        url (str): The URL to screenshot
        output_path (str): Path where to save the screenshot
        width (int): Browser window width
        height (int): Browser window height
    """
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page(viewport={'width': width, 'height': height})
        page.goto(url)
        page.screenshot(path=output_path)
        browser.close()
        print(f"Screenshot saved to: {output_path}")


def fetch_url_content(url: str) -> str:
    """
    Fetch content from a URL using requests
    
    Args:
        url (str): The URL to fetch
        
    Returns:
        str: The content of the URL
    """
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.text
    except requests.RequestException as e:
        print(f"Error fetching URL {url}: {e}")
        return ""


def parse_xml_content(xml_content: str) -> ET.Element:
    """
    Parse XML content using xml.etree.ElementTree
    
    Args:
        xml_content (str): XML content as string
        
    Returns:
        ET.Element: Parsed XML root element
    """
    try:
        root = ET.fromstring(xml_content)
        return root
    except ET.ParseError as e:
        print(f"Error parsing XML: {e}")
        return None


def url_encode(text: str) -> str:
    """
    URL encode text using urllib.parse
    
    Args:
        text (str): Text to encode
        
    Returns:
        str: URL encoded text
    """
    return urllib.parse.quote(text)


def url_decode(text: str) -> str:
    """
    URL decode text using urllib.parse
    
    Args:
        text (str): URL encoded text to decode
        
    Returns:
        str: Decoded text
    """
    return urllib.parse.unquote(text)


def main():
    """
    Main function that prompts for URL and takes screenshot
    """
    print("Screenshotter - Web Screenshot Tool")
    print("=" * 40)
    
    # Prompt user for URL
    while True:
        url = input("\nEnter the URL to screenshot: ").strip()
        
        if not url:
            print("ERROR: Please enter a valid URL!")
            continue
            
        # Add http:// if no protocol specified
        if not url.startswith(('http://', 'https://')):
            url = 'https://' + url
            print(f"Added protocol: {url}")
        
        # Validate URL format
        try:
            parsed_url = urllib.parse.urlparse(url)
            if not parsed_url.netloc:
                print("ERROR: Invalid URL format! Please try again.")
                continue
        except Exception:
            print("ERROR: Invalid URL format! Please try again.")
            continue
            
        break
    
    # Prompt for output filename
    output_file = input("\nEnter output filename (or press Enter for 'screenshot.png'): ").strip()
    if not output_file:
        output_file = "screenshot.png"
    elif not output_file.endswith(('.png', '.jpg', '.jpeg')):
        output_file += '.png'
    
    # Prompt for dimensions
    print("\nScreenshot dimensions:")
    try:
        width = input("Width (default 1920): ").strip()
        width = int(width) if width else 1920
        
        height = input("Height (default 1080): ").strip()
        height = int(height) if height else 1080
    except ValueError:
        print("WARNING: Invalid dimensions, using defaults (1920x1080)")
        width, height = 1920, 1080
    
    # Take the screenshot
    print(f"\nTaking screenshot of {url}...")
    print(f"Saving as: {output_file}")
    print(f"Size: {width}x{height}")
    
    try:
        take_screenshot(url, output_file, width, height)
        print(f"SUCCESS: Screenshot saved successfully!")
        
        # Show file info
        if os.path.exists(output_file):
            file_size = os.path.getsize(output_file)
            print(f"File size: {file_size:,} bytes")
            
    except Exception as e:
        print(f"ERROR: Error taking screenshot: {e}")
        print("TIP: Make sure the URL is accessible and try again.")


if __name__ == "__main__":
    main()
