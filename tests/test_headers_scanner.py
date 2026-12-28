from unittest.mock import Mock, patch

from headers_scanner import scan


def test_scan_reports_present_and_missing_headers():
    response = Mock()
    response.headers = {"X-Frame-Options": "DENY"}
    with patch("headers_scanner.requests.get", return_value=response):
        result = scan("https://example.com")
    assert result["X-Frame-Options"] == "DENY"
    assert result["Content-Security-Policy"] is None
