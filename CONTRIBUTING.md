# Contributing

VICP is an open protocol effort. Contributions should preserve a small universal core and put domain-specific semantics in versioned extensions.

## Before proposing a change
1. Read [the specification](SPECIFICATION.md), [threat model](docs/THREAT_MODEL.md) and relevant ADRs.
2. State whether the change affects the core, a schema, an adapter or an example.
3. Explain interoperability impact, privacy impact and migration behavior.
4. Add or update fixtures and tests.

## Development
- Python reference package requires Python 3.11 or later and has no runtime dependencies.
- Run: `python -m unittest discover -s tests -v`
- Keep the reference implementation deliberately small.
- Do not add secrets, private keys, personal data or unpublished user content to fixtures.

## Review principles
- Distinguish normative requirements from recommendations and implementation examples.
- Do not claim standards compliance without a conformance mapping and tests.
- Do not describe registration, hashes, signatures or tokens as proof of legal ownership.
- Security-sensitive changes require threat analysis and independent review.
- Breaking changes require a new schema version and migration notes.
