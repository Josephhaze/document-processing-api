# domain/services/version_guard.py

from domain.models import VersionHash
from domain.ports import HashStore, Notifier


class VersionGuard:
    """
    Pipeline gate: checks whether a PDF form has been modified
    since the last known good version.

    - If hash matches (or form is new) → allow automated processing
    - If hash differs → block processing, flag admin for re-annotation
    """

    def __init__(self, hash_store: HashStore, notifier: Notifier):
        self._hash_store = hash_store
        self._notifier = notifier

    async def check(self, form_id: str, pdf_bytes: bytes) -> bool:
        """
        Returns:
            True  → safe to process this form
            False → form has changed, do NOT process automatically
        """

        # Step 1: Compute fingerprint of the PDF we just fetched
        current = VersionHash.compute(pdf_bytes)

        # Step 2: Retrieve the fingerprint we stored last time
        stored = await self._hash_store.get(form_id)

        # Step 3: First time seeing this form — store and allow
        if stored is None:
            await self._hash_store.save(form_id, current)
            return True

        # Step 4: Hash matches — form unchanged, safe to proceed
        if current.matches(stored):
            return True

        # Step 5: Hash mismatch — bank updated the form
        await self._notifier.flag_version_mismatch(
            form_id=form_id,
            expected=stored,
            actual=current,
        )
        return False