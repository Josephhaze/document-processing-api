# domain/ports/hash_store.py

from abc import ABC, abstractmethod
from domain.models import VersionHash


class HashStore(ABC):
    """
    Contract: Persist and retrieve form version hashes.

    The domain doesn't know if this is Redis, Postgres, a JSON file,
    or an in-memory dict. It just needs get/save/delete.
    """

    @abstractmethod
    async def get(self, form_id: str) -> VersionHash | None:
        """
        Retrieve the known hash for a form.

        Returns:
            VersionHash if form has been seen before.
            None if this is a new form.
        """
        ...

    @abstractmethod
    async def save(self, form_id: str, hash: VersionHash) -> None:
        """Store the hash as the known good version for this form."""
        ...

    @abstractmethod
    async def delete(self, form_id: str) -> None:
        """Remove stored hash (e.g., when admin re-annotates a form)."""
        ...