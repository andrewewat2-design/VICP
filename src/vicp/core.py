"""Small, off-chain VICP v0.1 primitives.

This module intentionally does not implement cryptographic signatures, legal
ownership adjudication, authorization enforcement, or physical actuation.
"""
from __future__ import annotations

import hashlib
import json
import re
import uuid
from datetime import datetime
from typing import Any

PASSPORT_VERSION = "0.1.0"
_TWIN_ID = re.compile(r"^urn:vicp:[0-9a-fA-F-]{36}$")
_SHA256 = re.compile(r"^[a-f0-9]{64}$")
_ROLES = {"creator", "controller", "custodian", "operator", "rightsHolder"}


class PassportError(ValueError):
    """Raised when a VICP passport violates implemented core constraints."""


def new_twin_id() -> str:
    """Create a UUID-based VICP identifier."""
    return f"urn:vicp:{uuid.uuid4()}"


def sha256_fingerprint(data: bytes) -> dict[str, str]:
    """Return a content fingerprint for the exact bytes supplied."""
    if not isinstance(data, bytes):
        raise TypeError("data must be bytes")
    return {"algorithm": "sha-256", "digest": hashlib.sha256(data).hexdigest()}


def canonical_json_bytes(value: Any) -> bytes:
    """Deterministic local JSON encoding, not a claim of RFC 8785 compliance.

    For interoperable signatures, implementations must select and document a
    formal canonicalization and signature suite. This helper is for stable
    local serialization/fingerprinting only.
    """
    return json.dumps(
        value, sort_keys=True, separators=(",", ":"), ensure_ascii=False,
        allow_nan=False,
    ).encode("utf-8")


def passport_fingerprint(passport: dict[str, Any]) -> dict[str, str]:
    """Fingerprint this implementation's deterministic JSON serialization."""
    return sha256_fingerprint(canonical_json_bytes(passport))


def _is_datetime(value: Any) -> bool:
    if not isinstance(value, str):
        return False
    try:
        datetime.fromisoformat(value.replace("Z", "+00:00"))
        return "T" in value
    except ValueError:
        return False


def validate_passport(passport: dict[str, Any]) -> None:
    """Validate core v0.1 invariants; use the published JSON Schema as well."""
    if not isinstance(passport, dict):
        raise PassportError("passport must be an object")
    required = {
        "protocol", "schemaVersion", "id", "type", "createdAt",
        "updatedAt", "roles", "representations", "extensions",
    }
    missing = sorted(required - passport.keys())
    if missing:
        raise PassportError(f"missing required fields: {', '.join(missing)}")
    if passport["protocol"] != "VICP":
        raise PassportError("protocol must be VICP")
    if passport["schemaVersion"] != PASSPORT_VERSION:
        raise PassportError("unsupported schemaVersion")
    if not isinstance(passport["id"], str) or not _TWIN_ID.fullmatch(passport["id"]):
        raise PassportError("id must be a UUID-based urn:vicp identifier")
    if not isinstance(passport["type"], str) or not re.fullmatch(r"[a-z][a-z0-9._-]{0,127}", passport["type"]):
        raise PassportError("type must be a lowercase domain-neutral type label")
    for field in ("createdAt", "updatedAt"):
        if not _is_datetime(passport[field]):
            raise PassportError(f"{field} must be an RFC 3339-like date-time")
    if not isinstance(passport["roles"], list):
        raise PassportError("roles must be an array")
    for role in passport["roles"]:
        if not isinstance(role, dict) or role.get("role") not in _ROLES:
            raise PassportError("each role must use a recognized role name")
        if not isinstance(role.get("party"), str) or not role["party"].strip():
            raise PassportError("each role must identify a non-empty party")
    if not isinstance(passport["representations"], list):
        raise PassportError("representations must be an array")
    for rep in passport["representations"]:
        if not isinstance(rep, dict) or not all(k in rep for k in ("id", "mediaType", "uri")):
            raise PassportError("each representation requires id, mediaType and uri")
        integrity = rep.get("integrity")
        if integrity is not None:
            if not isinstance(integrity, dict) or integrity.get("algorithm") != "sha-256":
                raise PassportError("v0.1 representation integrity algorithm must be sha-256")
            if not isinstance(integrity.get("digest"), str) or not _SHA256.fullmatch(integrity["digest"]):
                raise PassportError("sha-256 digest must be 64 lowercase hexadecimal characters")
    if not isinstance(passport["extensions"], dict):
        raise PassportError("extensions must be an object")
    if "claims" in passport and not isinstance(passport["claims"], list):
        raise PassportError("claims must be an array")
    if "relationships" in passport and not isinstance(passport["relationships"], list):
        raise PassportError("relationships must be an array")
