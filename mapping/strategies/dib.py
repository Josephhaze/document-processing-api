# mapping/strategies/dib.py

from .base import BaseMappingStrategy
from domain.models import FieldMap


class DibMappingStrategy(BaseMappingStrategy):
    """
    DIB-specific mapping strategy.

    Inherits all base logic. Only overrides _resolve_field
    for fields that need special DIB-only handling that
    can't be expressed in YAML.
    """

    def _resolve_field(self, field_map: FieldMap, data: dict) -> str | None:

        # DIB-specific: Employer name must be uppercase
        if field_map.pdf_field_key == "Employer_Name":
            value = data.get(field_map.source_key)
            return value.upper() if value else None

        # DIB-specific: If salary < 15000, add a note field
        if field_map.pdf_field_key == "Salary_Note":
            salary = data.get("monthly_salary")
            if salary and float(salary) < 15000:
                return "Below minimum threshold - additional documentation required"
            return ""

        # Everything else — use the standard base logic
        return super()._resolve_field(field_map, data)