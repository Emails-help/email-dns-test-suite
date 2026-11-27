# Email DNS Test Suite

Open, reproducible email DNS conformance fixtures maintained by [Emails.help](https://emails.help/).

## Current scope

Early development: twelve SPF record-selection cases based on [RFC 7208 §4.5](https://www.rfc-editor.org/rfc/rfc7208#section-4.5). This is not a full SPF, DKIM or DMARC validator.

The additional `fixtures/spf-lookup-budget.json` dataset contains eight abstract evaluated-term traces for the global ten-term limit in [RFC 7208 §4.6.4](https://www.rfc-editor.org/rfc/rfc7208#section-4.6.4). These are not raw DNS query counts or full policy evaluations. The runner covers all eight datasets.

Additional datasets cover legacy RFC 7489 DMARC candidate selection (four cases) and RFC 6376 DKIM public-key p-tag presence/revocation (three cases). These are isolated smoke tests, not complete protocol validators. DMARC fixtures are explicitly versioned to the legacy specification.

Seven additional SPF initial DNS lookup cases cover NXDOMAIN, NODATA, SERVFAIL, REFUSED, timeout and record selection ([RFC 7208 §4.4](https://www.rfc-editor.org/rfc/rfc7208#section-4.4)). These use synthetic DNS responses, not live network queries.

Ten SPF IP syntax cases and six DKIM tag-list structural cases extend the suite to 50 fixtures before TXT concatenation coverage. The tag-list checker covers unfolded ASCII examples only; it does not validate cryptographic keys or full RFC grammar.

Five TXT character-string concatenation cases ([RFC 7208 §3.3](https://www.rfc-editor.org/rfc/rfc7208#section-3.3)) bring the total to 55 fixtures.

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

## License

MIT — see [LICENSE](LICENSE).
