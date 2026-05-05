# domain/services/data_orchestrator.py

from domain.ports import DocumentSource, InfoSheetSource, SalesforceSource
from domain.exceptions import SourceUnavailableError


class DataOrchestrator:
    """
    Fetches applicant data from three sources with strict priority.
    Documents > Info Sheet > Salesforce.

    For each field, the first source to provide a non-None value wins.
    Other sources are not consulted for that field.
    """

    def __init__(
            self,
            document_source: DocumentSource,
            info_sheet_source: InfoSheetSource,
            salesforce_source: SalesforceSource,
    ):
        # Ordered by priority — highest first
        self._sources = [
            document_source,
            info_sheet_source,
            salesforce_source,
        ]

    async def resolve(
            self, case_id: str, field_keys: list[str]
    ) -> dict[str, str]:
        """
        Fetch values for all requested fields using priority chain.

        Args:
            case_id: identifies the mortgage application
            field_keys: fields the PDF needs filled
                        e.g. ["full_name", "date_of_birth", "employer"]

        Returns:
            {field_key: value} for every field that at least one source provided.
            Fields that NO source could provide are omitted.

        Example:
            field_keys = ["full_name", "date_of_birth", "employer"]

            DocumentSource returns:  {"full_name": "Ahmad", "date_of_birth": None, "employer": None}
            InfoSheetSource returns: {"full_name": "Ahmad Ali", "date_of_birth": "1990-05-15", "employer": None}
            SalesforceSource returns: {"full_name": "A. Ali", "date_of_birth": "1990-05-15", "employer": "TechCorp"}

            Final result: {
                "full_name": "Ahmad",          ← from Documents (priority 1)
                "date_of_birth": "1990-05-15", ← from Info Sheet (priority 2, Documents had None)
                "employer": "TechCorp",        ← from Salesforce (priority 3, others had None)
            }
        """
        merged: dict[str, str] = {}
        remaining = set(field_keys)

        for source in self._sources:
            if not remaining:
                # All fields resolved — no need to call remaining sources
                break

            try:
                partial = await source.fetch(case_id, list(remaining))
            except SourceUnavailableError:
                # If a source is down, skip it — try next source
                # Don't let one failing source kill the entire process
                continue

            for key, value in partial.items():
                if value is not None and key not in merged:
                    merged[key] = value
                    remaining.discard(key)

        return merged