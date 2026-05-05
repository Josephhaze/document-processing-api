# domain/ports/pdf_engine.py

from abc import ABC, abstractmethod


class PdfFieldReader(ABC):
    """Contract: Extract interactive form field keys from a PDF."""

    @abstractmethod
    def extract_field_keys(self, pdf_bytes: bytes) -> list[str]:
        """
        Read the interactive form layer and return all field names.

        Args:
            pdf_bytes: raw PDF file

        Returns:
            List of field keys found in the PDF.
            e.g. ["Full_Name", "Date_of_Birth", "Text_Field_01", "Country_of_Residence"]
        """
        ...


class PdfFieldWriter(ABC):
    """Contract: Inject values into PDF form fields."""

    @abstractmethod
    def fill_fields(self, pdf_bytes: bytes, values: dict[str, str], form_id: str) -> bytes:
        """
        Write values into the PDF's interactive form fields.

        Args:
            pdf_bytes: the original PDF
            values: {field_key: value_to_inject}
                    e.g. {"Full_Name": "Ahmad Ali", "Date_of_Birth": "1990-05-15"}
            form_id: the id of the form to inject

        Returns:
            New PDF bytes with fields filled in.
        """
        ...