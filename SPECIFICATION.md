# VICP Core Specification — v0.1-draft

**Status:** Working draft. This document is a proposal for review, not a ratified standard.
**Version:** 0.1.0-draft
**Normative language:** The words MUST, MUST NOT, SHOULD, SHOULD NOT and MAY express requirements within this draft only.

## 1. Purpose

VICP defines a small, domain-neutral envelope for the identity, description, provenance and interoperability of digital twins. A twin may represent a digital being, physical object, machine, building, farm, organisation, ecosystem, creative work or virtual environment.

The protocol standardizes interoperable references and claims. It does not prescribe how a twin is rendered, simulated, taught, controlled or internally implemented.

## 2. Design principles

1. **Application independence:** a twin identifier MUST NOT be scoped only to the database of the application that created it.
2. **Domain neutrality:** the core MUST remain small; domain-specific semantics belong in versioned extensions.
3. **Claim-level trust:** provenance MUST be attached to specific claims, with issuer, time, evidence and verification status where available.
4. **Explicit roles:** creator, controller, custodian, operator and rights holder are distinct roles and MUST NOT be conflated.
5. **Privacy by default:** passports SHOULD contain references to private data rather than private data itself.
6. **Blockchain optionality:** registration, resolution and verification MUST be possible without a blockchain.
7. **Least authority:** an identity or signature MUST NOT by itself authorize a consequential action.
8. **Algorithm agility:** cryptographic algorithms MUST be identified explicitly so implementations can migrate safely.

## 3. Scope and non-goals

### In scope
- Persistent twin identifiers and versioned passports.
- Typed domain extensions and relationships.
- Representation references and SHA-256 content fingerprints.
- Claim-scoped provenance metadata.
- Registration, resolution and read-only query contracts.
- Access-policy declarations and event references.

### Out of scope for v0.1
- A universal simulation engine, AI runtime, sensor protocol or 3D editor.
- A universal ontology for every industry.
- Legal identity proof, title registration, copyright adjudication or proof of physical existence.
- Production key custody, identity recovery or a universal authorization enforcement service.
- Blockchain consensus, token issuance, exchange, price discovery or a financial instrument.
- Commands that directly actuate machinery, vehicles, buildings or other physical systems.

## 4. Terminology

See [Glossary](docs/GLOSSARY.md). A *digital twin* is a digital representation that is intentionally associated with a referent. The referent may be physical, digital, fictional, collective or conceptual. The association itself may be self-declared and is not automatically proof that the referent exists or that the association is legally valid.

## 5. Twin identifier

A VICP identifier is a globally unique, persistent identifier. The reference implementation generates identifiers in the form `urn:vicp:<UUID>`. Implementations MAY support resolvable HTTPS identifiers or DID methods through adapters, but v0.1 does not mandate a DID method or blockchain.

Identifiers MUST NOT be reassigned to a different twin. If a twin is retired, its record SHOULD remain resolvable as retired/tombstoned subject to privacy and legal obligations. A model, avatar, file, runtime or hosting provider changing MUST NOT require a new twin identifier unless the represented entity or identity boundary itself changes.

## 6. Passport

A passport is a versioned JSON document conforming to [the v0.1 JSON Schema](schemas/v0.1/twin-passport.schema.json). Required top-level fields are:
- `protocol`: fixed value `VICP`.
- `schemaVersion`: passport schema version.
- `id`: persistent twin identifier.
- `type`: domain-neutral type label.
- `createdAt` and `updatedAt`: RFC 3339 timestamps.
- `roles`: explicit role references.
- `representations`: zero or more representations.
- `extensions`: domain-specific data, namespaced by URI.

A passport describes a twin; it is not itself a certificate of truth, ownership or safety. Consumers MUST treat unrecognized extensions as opaque and MUST NOT silently reinterpret them.

## 7. Roles and rights

The following roles are intentionally separate:
- **creator:** person or organization that created the digital representation or record.
- **controller:** entity currently authorized to administer the twin record.
- **custodian:** entity responsible for holding or maintaining data or infrastructure.
- **operator:** entity operating a connected system or service.
- **rightsHolder:** entity claiming specified intellectual-property or other rights.

A role assignment is a claim, not legal adjudication. Rights SHOULD include a rights type, scope, basis and evidence reference. A token, registry entry or cryptographic signature MUST NOT be interpreted as automatically transferring copyright, a licence, ownership of a physical object or other legal title.

## 8. Representations and content integrity

A representation references a file, endpoint or external resource and MAY include media type, format, version and integrity metadata. The default fingerprint algorithm in v0.1 is `sha-256`, represented as a lowercase hexadecimal digest of the exact bytes being fingerprinted.

Implementations MUST record the algorithm identifier with the digest. They MUST NOT silently treat SHA-1 as equivalent to SHA-256. A digest demonstrates that bytes match a previously recorded digest; it does not prove originality, authorship, authenticity, safety or ownership.

## 9. Provenance claims

Provenance is modeled as individual claims, not a single global trust score. A claim SHOULD include:
- stable claim identifier;
- subject twin identifier;
- predicate and asserted value;
- issuer;
- issued-at time;
- evidence references;
- verification status and method, if any;
- optional signature envelope.

A signature can demonstrate that a key signed a defined message. It does not establish that the issuer's assertion is true or that the key holder has legal authority. Verification MUST be reported separately from truth or legal validity.

V0.1 defines the data shape but does not claim a production-ready signature suite. Any implementation that signs JSON MUST specify canonicalization, domain separation, key format, signature algorithm, key rotation and revocation behavior. Do not invent these details locally and call the result interoperable.

## 10. Relationships

Relationships are typed, directed links between twin identifiers, such as `partOf`, `componentOf`, `locatedIn`, `derivedFrom`, `depicts`, `operatedBy` or domain-specific predicates. Implementations SHOULD preserve the issuer and time of relationship assertions. A relationship is not proof of legal ownership or physical containment.

## 11. Interaction model

VICP describes four interaction patterns:
- **Resolve:** retrieve a public passport by identifier.
- **Query:** request permitted fields or claims.
- **Subscribe:** receive authorized change notifications (not implemented in v0.1 reference runtime).
- **Act:** request an operation from a domain runtime.

Act is intentionally not an identity-layer permission. A receiving system MUST apply its own authentication, authorization, safety interlocks, human-approval requirements and domain rules. V0.1 reference implementation exposes no actuation endpoint.

## 12. Minimal API contract

Transport is implementation-defined in v0.1. An interoperable service SHOULD expose equivalents of:

| Operation | Input | Result |
|---|---|---|
| Register | Valid passport | Canonical twin ID and stored passport version |
| Resolve | Twin ID | Passport or not-found/retired result |
| Query | Twin ID + requested fields | Authorized subset or denial |
| Verify fingerprint | Bytes + algorithm + digest | Match / mismatch / unsupported algorithm |

Errors SHOULD be machine-readable and distinguish malformed input, unsupported schema, conflict, not found, forbidden and internal failure.

## 13. Security and privacy

See [Threat Model](docs/THREAT_MODEL.md) and [Security Policy](SECURITY.md). Public passports SHOULD avoid personal data, secrets, precise private location, private memories, credentials and unpublished content. Use access-controlled external references for sensitive material. Minors and educational records require additional safeguarding and lawful guardian/learner controls.

## 14. Interoperability strategy

VICP is an integration envelope, not a replacement for established domain standards. Candidate adapters include W3C DID and Verifiable Credentials, ETSI NGSI-LD, Asset Administration Shell, W3C Web of Things and glTF. Adapter work MUST pin exact versions and map semantics explicitly. Naming a standard here does not imply conformance or certification.

## 15. Conformance

A v0.1 implementation SHOULD pass the JSON schema and fixture tests, preserve identifiers and role distinctions, verify SHA-256 fingerprints, treat unknown extensions safely, and avoid treating registration/signatures as proof of legal rights or real-world truth. Independent interoperability testing is required before describing VICP as interoperable across implementations.

## 16. Versioning and change

The schema version is explicit. Backward-incompatible changes require a new major schema version. Implementations MUST reject unsupported major versions rather than silently reinterpret them. The project will record significant decisions in architecture decision records (ADRs).

## 17. Known limitations

V0.1 is an early draft. It lacks a finalized identifier resolution standard, canonical signed-claim format, key recovery model, distributed trust governance, production authorization service, formal privacy assessment and independent security audit. These are open work items, not solved features.
