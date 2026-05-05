from domain.ports import FormRepository


class BrokerHubClient(FormRepository):
    def __init__(self):
        ...

    def fetch(self, form_id: str) -> bytes:
        ...