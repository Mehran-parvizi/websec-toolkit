#!/usr/bin/env python3
"""Security headers scanner.

Fetches a URL and reports which common security headers are present or missing.
Use only on targets you are authorized to test.
"""
import sys

import requests

SECURITY_HEADERS = {
    "Content-Security-Policy": "Mitigates XSS and injection attacks",
    "Strict-Transport-Security": "Enforces HTTPS",
    "X-Frame-Options": "Prevents clickjacking",
    "X-Content-Type-Options": "Prevents MIME sniffing",
    "Referrer-Policy": "Controls referrer information",
    "Permissions-Policy": "Restricts browser features",
}


def scan(url: str, timeout: int = 10) -> dict:
    response = requests.get(url, timeout=timeout, allow_redirects=True)
    return {header: response.headers.get(header) for header in SECURITY_HEADERS}


def main() -> int:
    if len(sys.argv) < 2:
        print("Usage: python3 headers_scanner.py <url>")
        return 1
    url = sys.argv[1]
    try:
        results = scan(url)
    except requests.RequestException as exc:
        print(f"Request failed: {exc}")
        return 1
    for header, value in results.items():
        status = "present" if value else "MISSING"
        print(f"[{status:7}] {header}")
        if value:
            print(f"          {value}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
