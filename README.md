# Screenshotter

A Python project for taking screenshots and web scraping using Playwright, requests, and other useful libraries.

## Features

- **Screenshot Capture**: Take screenshots of web pages using Playwright
- **HTTP Requests**: Make HTTP requests using the requests library
- **XML Parsing**: Parse XML content using xml.etree.ElementTree
- **URL Encoding/Decoding**: Handle URL encoding and decoding with urllib

## Setup

1. **Activate the virtual environment**:
   ```bash
   # On Windows
   .\venv\Scripts\Activate.ps1
   
   # On macOS/Linux
   source venv/bin/activate
   ```

2. **Install dependencies** (if not already installed):
   ```bash
   pip install -r requirements.txt
   ```

3. **Install Playwright browsers** (if not already installed):
   ```bash
   playwright install
   ```

## Usage

Run the main script:
```bash
python main.py
```

## Project Structure

```
screenshotter/
├── venv/                 # Virtual environment
├── main.py              # Main application file
├── requirements.txt     # Python dependencies
├── .gitignore          # Git ignore file
└── README.md           # This file
```

## Dependencies

- **requests**: For making HTTP requests
- **playwright**: For browser automation and screenshots
- **xml.etree.ElementTree**: Built-in Python library for XML parsing
- **urllib**: Built-in Python library for URL handling

## Examples

### Taking a Screenshot
```python
from main import take_screenshot
take_screenshot("https://example.com", "my_screenshot.png")
```

### Making HTTP Requests
```python
from main import fetch_url_content
content = fetch_url_content("https://api.example.com/data")
```

### URL Encoding/Decoding
```python
from main import url_encode, url_decode
encoded = url_encode("Hello World!")
decoded = url_decode(encoded)
```

## Notes

- The virtual environment is already set up and activated
- All required packages are installed
- Playwright browsers are downloaded and ready to use
- Standard library modules (xml.etree.ElementTree, urllib) don't need installation
