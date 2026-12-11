import unittest

from vicp.core import (
    PassportError, new_twin_id, passport_fingerprint,
    sha256_fingerprint, validate_passport,
)


def sample_passport():
    return {
        "protocol": "VICP",
        "schemaVersion": "0.1.0",
        "id": new_twin_id(),
        "type": "machine.component",
        "name": "Bearing assembly",
        "createdAt": "2026-12-11T10:00:00Z",
        "updatedAt": "2026-12-11T10:00:00Z",
        "roles": [
            {"role": "creator", "party": "did:example:maker"},
            {"role": "controller", "party": "did:example:operator"}
        ],
        "representations": [{
            "id": "cad-main",
            "mediaType": "model/step",
            "uri": "https://example.invalid/bearing.step",
            "integrity": sha256_fingerprint(b"sample CAD bytes")
        }],
        "extensions": {"https://example.invalid/vicp/machine/v1": {"material": "steel"}}
    }


class CoreTests(unittest.TestCase):
    def test_new_id_shape(self):
        self.assertRegex(new_twin_id(), r"^urn:vicp:[0-9a-fA-F-]{36}$")

    def test_sha256_known_vector(self):
        self.assertEqual(
            sha256_fingerprint(b"abc")["digest"],
            "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad",
        )

    def test_valid_passport(self):
        validate_passport(sample_passport())

    def test_missing_field_rejected(self):
        passport = sample_passport()
        del passport["roles"]
        with self.assertRaises(PassportError):
            validate_passport(passport)

    def test_sha1_rejected_for_representation(self):
        passport = sample_passport()
        passport["representations"][0]["integrity"] = {
            "algorithm": "sha-1", "digest": "a" * 40
        }
        with self.assertRaises(PassportError):
            validate_passport(passport)

    def test_bad_digest_rejected(self):
        passport = sample_passport()
        passport["representations"][0]["integrity"]["digest"] = "z" * 64
        with self.assertRaises(PassportError):
            validate_passport(passport)

    def test_role_separation_preserved(self):
        passport = sample_passport()
        self.assertNotEqual(passport["roles"][0]["role"], passport["roles"][1]["role"])
        validate_passport(passport)

    def test_passport_fingerprint_is_stable(self):
        passport = sample_passport()
        self.assertEqual(passport_fingerprint(passport), passport_fingerprint(passport))


if __name__ == "__main__":
    unittest.main()
