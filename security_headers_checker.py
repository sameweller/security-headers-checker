#!/usr/bin/env python3
"""Check the security headers of a website.

Usage:
    python3 security_headers_checker.py https://example.com

Prints which recommended security headers are present, which are
missing, and a simple score. Uses only the Python standard library.
"""

import sys
import urllib.request
import urllib.error

RECOMMENDED = {
    "strict-transport-security": "Forces HTTPS and prevents downgrade attacks",
    "content-security-policy": "Controls which sources the page may load from",
    "x-content-type-options": "Stops browsers guessing content types (should be nosniff)",
    "x-frame-options": "Protects against clickjacking (or use CSP frame-ancestors)",
    "referrer-policy": "Controls how much referrer information is shared",
    "permissions-policy": "Limits browser features such as camera and microphone",
}


def fetch_headers(url):
    request = urllib.request.Request(url, headers={"User-Agent": "security-headers-checker"})
    try:
        with urllib.request.urlopen(request, timeout=15) as response:
            return response.status, {k.lower(): v for k, v in response.headers.items()}
    except urllib.error.HTTPError as error:
        return error.code, {k.lower(): v for k, v in error.headers.items()}


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    url = sys.argv[1]
    if not url.startswith(("http://", "https://")):
        url = "https://" + url
    status, headers = fetch_headers(url)
    print(f"{url} responded with HTTP {status}\n")
    present = 0
    for name, purpose in RECOMMENDED.items():
        if name in headers:
            present += 1
            print(f"[OK]      {name}: {headers[name]}")
        else:
            print(f"[MISSING] {name} - {purpose}")
    score = round(present / len(RECOMMENDED) * 100)
    print(f"\nScore: {present}/{len(RECOMMENDED)} headers present ({score}%)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
