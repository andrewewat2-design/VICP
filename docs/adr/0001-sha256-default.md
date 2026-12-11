# ADR 0001: SHA-256 as the v0.1 content fingerprint default

- **Status:** Accepted for v0.1
- **Decision date:** 2026-12-11

## Context

VICP needs a content-integrity mechanism for representations and evidence references. SHA-1 is unsuitable for new security-sensitive integrity designs because practical collision attacks undermine its collision-resistance assumptions.

## Decision

VICP v0.1 uses SHA-256 as the default and only accepted representation fingerprint algorithm in the v0.1 schema and reference implementation. The algorithm identifier is explicitly stored as `sha-256`; digests are 64 lowercase hexadecimal characters.

## Consequences

- Consumers can identify the algorithm without guessing.
- Implementations must not silently reinterpret SHA-1 digests as SHA-256.
- Algorithm agility remains part of the protocol design; future algorithms require explicit identifiers and versioned migration guidance.
- SHA-256 only binds bytes to a digest. It does not prove authorship, originality, authenticity, ownership or truth.
