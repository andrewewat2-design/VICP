# VICP — Universal Digital Twin Identity, Provenance & Interoperability Protocol

VICP is an open protocol foundation for identifying, describing, verifying and connecting digital twins across applications and domains.

Its scope is deliberately universal: digital beings, physical assets, machines, buildings, farms, organisations, ecosystems, creative works and virtual environments can share a small interoperable core while retaining domain-specific extensions.

## Core principle

> Every digital twin should be identifiable, verifiable and portable without depending on the application that created it.

## Status

**Early design and reference implementation — not a finalized standard.** The v0.1 work is an experimental, off-chain foundation. It is not a production identity system, legal ownership registry, financial instrument, safety certification or proof that a represented real-world entity exists.

## v0.1 boundaries

- SHA-256 content fingerprints with explicit algorithm identifiers.
- Versioned JSON passports and domain extensions.
- Explicit separation of creator, controller, custodian, operator and rights holder.
- Claim-scoped provenance and signed attribution envelopes.
- Local/off-chain registry and resolver reference implementation.
- No blockchain dependency, public token, real-money economy or live physical actuation.

## Start here

- [Protocol specification](SPECIFICATION.md)
- [Threat model and trust boundaries](docs/THREAT_MODEL.md)
- [Glossary](docs/GLOSSARY.md)
- [Architecture decisions](docs/adr/)
- [JSON Schema](schemas/v0.1/twin-passport.schema.json)
- [Examples](examples/)
- [Contributing](CONTRIBUTING.md)
- [Security policy](SECURITY.md)

## Reference implementation

The Python package in `src/vicp` provides passport validation, SHA-256 fingerprinting, and a small SQLite-backed local registry. It is an interoperability aid, not a mandatory runtime. The protocol is intended to support independent implementations in other languages.

## License

The code is licensed under Apache-2.0. Protocol documentation is licensed under CC BY 4.0. See [LICENSE](LICENSE) and [LICENSE-DOCS](LICENSE-DOCS).
