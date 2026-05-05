from domain.ports import DocumentSource

class StubDocumentSource(DocumentSource):

    _DATA = {
        "city": "Sample City",
        "country": "Sample Country",
        "email": "demo@example.com",
        "pobox": "0000",
        "mobile": "0500000000",
    }

    async def fetch(self, case_id: str, field_keys: list[str]) -> dict:
        return {k: self._DATA[k] for k in field_keys if k in self._DATA}