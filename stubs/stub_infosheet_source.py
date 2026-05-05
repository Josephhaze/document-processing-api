from domain.ports import InfoSheetSource

class StubInfosheetSource(InfoSheetSource):

    _DATA = {
        "first_name": "Test",
        "last_name": "User",
        "date_of_birth": "01/01/1990",
        "broker_name": "Demo Broker",
        "referring_staff_broker": "Demo Staff",
        "broker_mobile": "0500000000",
        "broker_email": "demo@example.com",
        "myhome_rel": 1,
        "rate_review_option": 0,
        "rate_review_period": "A. 12 Months Eibor (Annual review - January)",
        "myhome_customer_name": "Test User",
        "is_life_takaful": 0,
        "is_property_takaful": 2,
        "no_of_applicants": "1",
        "preferred_language": "English",
    }

    async def fetch(self, case_id: str, field_keys: list[str]) -> dict:
        return {k: self._DATA[k] for k in field_keys if k in self._DATA}