from dataclasses import dataclass
from enum import Enum
from typing import Any


class ResolverType(str, Enum):
    """How should this field's value be determined?"""
    DIRECT = "direct"           # Simple 1:1: pdf_field → data_key
    COMPUTED = "computed"       # Calculated: e.g., age from date_of_birth
    CONDITIONAL = "conditional" # Branch logic: e.g., DIB wants alpha-3 country code


@dataclass(frozen=True)
class FieldMap:
    """
    Maps a single PDF form field to its data source and resolution method.

    Example:
        FieldMap(
            pdf_field_key="Text_Field_01",    # what the PDF calls this field
            source_key="full_name",            # what our data sources call it
            resolver_type=ResolverType.DIRECT  # just copy the value as-is
        )

        FieldMap(
            pdf_field_key="Applicant_Age",
            source_key="date_of_birth",
            resolver_type=ResolverType.COMPUTED  # calculate age from DOB
        )
    """
    pdf_field_key: str      # The field name inside the interactive PDF
    source_key: str         # The key to look up in your data sources
    resolver_type: ResolverType