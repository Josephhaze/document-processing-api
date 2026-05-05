# domain/ports/data_sources.py

from abc import ABC, abstractmethod


class DataSource(ABC):
    """
    Base contract for any data source that provides applicant information.

    All three sources share the same interface.
    This is what makes the priority chain in DataOrchestrator possible —
    it doesn't care WHICH source it's talking to, just that it can
    call .fetch() on each one.
    """

    @abstractmethod
    async def fetch(
            self, case_id: str, field_keys: list[str]
    ) -> dict[str, str | None]:
        """
        Fetch values for the requested fields.

        Args:
            case_id: identifies the mortgage application
            field_keys: e.g. ["full_name", "date_of_birth", "employer"]

        Returns:
            Dict of {field_key: value} for fields this source CAN provide.
            Value is None if the source doesn't have that field.

        Example return:
            {"full_name": "Ahmad Ali", "date_of_birth": "1990-05-15", "employer": None}
        """
        ...


class DocumentSource(DataSource, ABC):
    """Data extracted from uploaded documents (passport, visa, salary cert, etc.)"""
    ...


class InfoSheetSource(DataSource, ABC):
    """Data from the analyst-filled info sheet."""
    ...


class SalesforceSource(DataSource, ABC):
    """Data from Salesforce CRM."""
    ...