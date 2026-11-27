# Email DNS Test Suite

Open, reproducible email DNS conformance fixtures maintained by [Emails.help](https://emails.help/).

## Current scope

Early development: six SPF record-selection cases based on [RFC 7208 §4.5](https://www.rfc-editor.org/rfc/rfc7208#section-4.5). This is not yet a full SPF validator or DKIM/DMARC test suite.

## Quick start

Python 3.10+; no third-party dependencies.

```sh
python email_dns_suite.py
python -m unittest discover -s tests
```

## Use with your own implementation

Read fixtures/spf.json and pass each case's txt array to your record-selection implementation. Compare its normalized result with expected: none, selected, or permerror. Each array entry represents one complete TXT resource record after concatenation of its character strings. Selected means a candidate was found, not that its syntax or policy is valid.

The included reference runner is a smoke test, not independent proof of conformance.

## Roadmap

- SPF syntax, DNS lookup limits and error handling
- DKIM public-key record parsing
- DMARC discovery and policy parsing
- Independent implementation adapters

Contributions with precise standards references and synthetic fixtures are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).
