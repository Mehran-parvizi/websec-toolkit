# websec-toolkit

Small Python tools for web security testing.

## headers_scanner.py

Fetches a URL and reports whether common security headers are present.

### Usage

    pip install -r requirements.txt
    python3 headers_scanner.py https://example.com

### Example output

    [present] Content-Security-Policy
              default-src 'self'
    [MISSING] Strict-Transport-Security
    [present] X-Frame-Options
              DENY

## Tests

    python3 -m pytest

## Disclaimer

Use only on targets you are authorized to test.
