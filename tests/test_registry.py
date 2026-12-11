import tempfile
import unittest
from pathlib import Path

from vicp.core import new_twin_id
from vicp.registry import LocalRegistry, TwinNotFoundError


def passport():
    return {
        "protocol": "VICP", "schemaVersion": "0.1.0", "id": new_twin_id(),
        "type": "digital-being", "createdAt": "2026-12-11T10:00:00Z",
        "updatedAt": "2026-12-11T10:00:00Z",
        "roles": [{"role": "creator", "party": "creator:example"}],
        "representations": [], "extensions": {}
    }


class RegistryTests(unittest.TestCase):
    def test_register_and_resolve(self):
        with LocalRegistry() as registry:
            item = passport()
            result = registry.register(item)
            self.assertEqual(result["id"], item["id"])
            self.assertEqual(registry.resolve(item["id"]), item)

    def test_duplicate_id_cannot_overwrite(self):
        with LocalRegistry() as registry:
            item = passport()
            registry.register(item)
            with self.assertRaises(ValueError):
                registry.register(item)

    def test_unknown_id(self):
        with LocalRegistry() as registry:
            with self.assertRaises(TwinNotFoundError):
                registry.resolve("urn:vicp:00000000-0000-0000-0000-000000000000")

    def test_file_database_survives_reopen(self):
        with tempfile.TemporaryDirectory() as directory:
            db = Path(directory) / "vicp.sqlite"
            item = passport()
            with LocalRegistry(db) as registry:
                registry.register(item)
            with LocalRegistry(db) as registry:
                self.assertEqual(registry.resolve(item["id"]), item)


if __name__ == "__main__":
    unittest.main()
