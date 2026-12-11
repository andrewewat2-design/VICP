# VICP v0.1 Threat Model

## Assets to protect
- Integrity and continuity of twin identifiers and passport history.
- Integrity of representation fingerprints and provenance evidence.
- Confidentiality of personal, commercial, educational and operational data.
- Integrity of role and authorization assertions.
- Safety of connected physical systems and AI agents.

## Trust boundaries
VICP core data is not inherently trusted. A passport may be self-authored, copied, stale, malicious or misleading. External evidence providers, storage hosts, resolver operators, key holders, domain runtimes and blockchain networks (if later added) are separate trust domains.

## Threats and mitigations

| Threat | Example | v0.1 mitigation / limitation |
|---|---|---|
| Identifier squatting | Attacker registers a name resembling a known entity | UUID identifiers; no claim of real-world identity verification |
| False provenance | Creator asserts a false origin | Claim-level issuer/evidence metadata; independent verification remains external |
| Key compromise | Signing key is stolen | Signature suite and recovery not finalized; do not use for high-value authorization |
| Replay or substitution | Old claim or representation is reused | Timestamp/version fields and fingerprints; robust anti-replay protocol is future work |
| Malicious payload | Consumer processes unsafe extension content | Treat unknown extensions as data; do not execute content |
| Privacy leakage | Passport exposes home address or student details | Minimize public data; reference private data through controlled systems |
| Resolver compromise | Resolver serves altered or unavailable records | Verify fingerprints/signatures independently; v0.1 registry is local only |
| Role confusion | Token holder treated as copyright owner | Separate roles; explicit warning that tokens do not transfer legal rights |
| Unsafe actuation | Identity record triggers machine action | No actuation endpoint; domain safety authorization required |
| Denial of service | Registry flooded with registrations | Local prototype has no production quotas or abuse controls |

## Security assumptions
- SHA-256 is used only as a content-integrity primitive.
- The reference registry is a local development component, not a trusted public registry.
- The current Python implementation does not sign or verify provenance claims.
- Schema validity is not evidence of truth, safety, legal ownership or identity.
- A valid signature proves control of a key at signing time only under the selected verification assumptions.

## Required before production
Finalize canonicalization and signature suites; key rotation, revocation and recovery; access-control enforcement; abuse prevention; privacy assessment; independent code and protocol review; supply-chain controls; and domain-specific safety assurance.
