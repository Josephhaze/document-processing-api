from domain.ports import PdfFieldWriter as PdfFieldWriterPort
from PyPDFForm import PdfWrapper
from io import BytesIO


class PDFFieldWriter(PdfFieldWriterPort):

    def fill_fields(self, pdf_bytes: bytes, values: dict[str, str], form_id: str) -> bytes:
        pdf = PdfWrapper(
            BytesIO(pdf_bytes),
            need_appearances=True,
            use_full_widget_name=True,
        )

        filled_pdf = pdf.fill(values, flatten=False)
        filled_pdf.write(f"stubs/forms/output/{form_id}.pdf")
        return filled_pdf.read()
