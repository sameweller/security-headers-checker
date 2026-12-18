# Security Headers Checker

A small Python tool that checks which recommended security headers a website sends, and explains what each missing header does.

## Usage

```bash
python3 security_headers_checker.py https://example.com
```

Example output:

```text
https://example.com responded with HTTP 200

[OK]      strict-transport-security: max-age=31556952
[MISSING] content-security-policy - Controls which sources the page may load from
[MISSING] x-content-type-options - Stops browsers guessing content types (should be nosniff)

Score: 1/6 headers present (17%)
```

## Headers checked

- Strict-Transport-Security
- Content-Security-Policy
- X-Content-Type-Options
- X-Frame-Options
- Referrer-Policy
- Permissions-Policy

No dependencies. Python 3.8 or newer, standard library only.

## License

MIT
