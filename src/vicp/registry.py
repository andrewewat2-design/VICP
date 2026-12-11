"""SQLite-backed local/off-chain VICP registry."""
from __future__ import annotations

import json
import sqlite3
from pathlib import Path
from typing import Any

from .core import canonical_json_bytes, passport_fingerprint, validate_passport


class TwinNotFoundError(LookupError):
    pass


class LocalRegistry:
    """Minimal local registry; not a distributed resolver or access-control service."""

    def __init__(self, database: str | Path = ":memory:") -> None:
        self._db = sqlite3.connect(str(database))
        self._db.execute("""
            CREATE TABLE IF NOT EXISTS twins (
                twin_id TEXT PRIMARY KEY,
                passport_json TEXT NOT NULL,
                passport_digest TEXT NOT NULL,
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL
            )
        """)
        self._db.commit()

    def register(self, passport: dict[str, Any]) -> dict[str, str]:
        validate_passport(passport)
        encoded = canonical_json_bytes(passport).decode("utf-8")
        fingerprint = passport_fingerprint(passport)["digest"]
        try:
            self._db.execute(
                "INSERT INTO twins VALUES (?, ?, ?, ?, ?)",
                (passport["id"], encoded, fingerprint, passport["createdAt"], passport["updatedAt"]),
            )
            self._db.commit()
        except sqlite3.IntegrityError as exc:
            raise ValueError("twin identifier already registered; identifiers are not overwritten") from exc
        return {"id": passport["id"], "passportDigest": fingerprint}

    def resolve(self, twin_id: str) -> dict[str, Any]:
        row = self._db.execute(
            "SELECT passport_json FROM twins WHERE twin_id = ?", (twin_id,)
        ).fetchone()
        if row is None:
            raise TwinNotFoundError(twin_id)
        return json.loads(row[0])

    def close(self) -> None:
        self._db.close()

    def __enter__(self) -> "LocalRegistry":
        return self

    def __exit__(self, *_: object) -> None:
        self.close()
