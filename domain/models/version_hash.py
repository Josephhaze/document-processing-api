import hashlib
from dataclasses import dataclass


@dataclass(frozen=True)
class VersionHash:
    """
    SHA-256 fingerprint of a PDF form file.

    Used to detect when a bank has updated their form template.
    If the hash changes, processing is paused for that form to
    prevent data being injected into wrong/moved fields.
    """
    value: str

    @staticmethod
    def compute(pdf_bytes: bytes) -> "VersionHash":
        """Generate hash from raw PDF bytes."""
        digest = hashlib.sha256(pdf_bytes).hexdigest()
        return VersionHash(value=digest)

    def matches(self, other: "VersionHash") -> bool:
        """Compare two hashes safely."""
        return self.value == other.value