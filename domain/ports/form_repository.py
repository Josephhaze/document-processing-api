# domain/ports/form_repository.py

from abc import ABC, abstractmethod


class FormRepository(ABC):
    """
    Contract: "Give me a PDF file by its form ID."

    The domain doesn't know WHERE PDFs are stored.
    Could be Broker Hub, S3, local filesystem — doesn't matter.
    """

    @abstractmethod
    async def fetch(self, form_id: str) -> bytes:
        """
        Fetch a PDF form by its identifier.

        Args:
            form_id: e.g. "dib_application_form_v3"

        Returns:
            Raw PDF file as bytes

        Raises:
            FormNotFoundError: if form doesn't exist
        """
        ...
