# domain/ports/notifier.py

from abc import ABC, abstractmethod
from domain.models import VersionHash


class Notifier(ABC):
    """
    Contract: Notify administrators about system events.

    The domain doesn't know if notifications go to Slack, email,
    a message queue, or a database flag. It just needs to send them.
    """

    @abstractmethod
    async def flag_version_mismatch(
            self,
            form_id: str,
            expected: VersionHash,
            actual: VersionHash,
    ) -> None:
        """
        Alert admin that a bank has updated their form.

        Args:
            form_id: which form changed
            expected: the hash we had stored (known good version)
            actual: the hash we just computed (new version)
        """
        ...