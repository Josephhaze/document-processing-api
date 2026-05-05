from domain.ports import SalesforceSource

class StubSalesForceSource(SalesforceSource):

    _DATA = {
        "remarks": "Demo testing with stubs",
        "tenure_of_finance": 180,
        "applicant_type": "Primary"
    }

    async def fetch(self, case_id: str, field_keys: list[str]) -> dict:
        return {k: self._DATA[k] for k in field_keys if k in self._DATA}