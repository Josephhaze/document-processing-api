from domain.ports import FormRepository
from pathlib import Path


def _read_pdf_as_bytes(form_path: str) -> bytes:
    with open(form_path, "rb") as f:
        pdf_bytes = f.read()
    return pdf_bytes


class StubFormRepository(FormRepository):

    async def fetch(self, form_id: str) -> bytes:
        form_path = Path("stubs/forms") / f"{form_id}.pdf"
        return _read_pdf_as_bytes(str(form_path))
