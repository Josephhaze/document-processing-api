from domain.ports import PdfFieldReader as PdfFieldReaderPort
from PyPDFForm import PdfWrapper
from io import BytesIO


class PDFFieldReader(PdfFieldReaderPort):

    def extract_field_keys(self, pdf_bytes: bytes) -> list[str]:
        pdf = PdfWrapper(
            BytesIO(pdf_bytes),
            need_appearances=True,
            use_full_widget_name=True,
        )

        schema = pdf.schema
        return list(schema.get("properties", {}).keys())
