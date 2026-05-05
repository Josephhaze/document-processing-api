# mapping/strategies/base.py

from abc import ABC
from domain.models import FieldMap, ResolverType
from mapping.resolvers.direct import DirectResolver
from mapping.resolvers.computed import ComputedResolver
from mapping.resolvers.conditional import ConditionalResolver
from mapping.resolvers.base import FieldResolver


class BaseMappingStrategy(ABC):
    """
    Base class for all bank mapping strategies.

    Holds the YAML-loaded field mappings and processes them
    using the appropriate resolver for each field.

    Subclasses can override _resolve_field() for bank-specific
    logic that can't be expressed in YAML.
    """

    def __init__(self, field_maps: list[FieldMap]):
        self._field_maps = field_maps

        # Resolver registry — maps resolver type to resolver instance
        self._resolvers: dict[ResolverType, FieldResolver] = {
            ResolverType.DIRECT: DirectResolver(),
            ResolverType.COMPUTED: ComputedResolver(),
            ResolverType.CONDITIONAL: ConditionalResolver(),
        }

    def map(
            self, pdf_field_keys: list[str], data: dict[str, str]
    ) -> dict[str, str]:
        """
        Process all field mappings and return {pdf_field_key: value}.

        Args:
            pdf_field_keys: fields found in the PDF
                            (from PdfFieldReader.extract_field_keys)
            data: merged data from DataOrchestrator

        Returns:
            {pdf_field_key: resolved_value} for all fields that could be resolved
        """
        result: dict[str, str] = {}

        # Build a lookup: pdf_field_key → FieldMap
        mapping_lookup = {fm.pdf_field_key: fm for fm in self._field_maps}

        for pdf_field_key in pdf_field_keys:
            field_map = mapping_lookup.get(pdf_field_key)

            if field_map is None:
                # This PDF field has no mapping defined — skip it
                continue

            value = self._resolve_field(field_map, data)

            if value is not None:
                result[pdf_field_key] = value

        return result

    def _resolve_field(
            self, field_map: FieldMap, data: dict[str, str]
    ) -> str | None:
        """
        Resolve a single field's value.

        Subclasses override THIS method to add bank-specific logic
        that can't be expressed in YAML/resolvers.
        """
        resolver = self._resolvers.get(field_map.resolver_type)

        if resolver is None:
            return None

        return resolver.resolve(
            source_key=field_map.source_key,
            data=data,
        )

    def get_source_keys(self, pdf_field_keys: list[str]) -> list[str]:
        """
        Given the PDF's field keys, return the source keys
        the orchestrator needs to fetch from data sources.
        """
        mapping_lookup = {fm.pdf_field_key: fm for fm in self._field_maps}
        source_keys = []

        for pdf_key in pdf_field_keys:
            field_map = mapping_lookup.get(pdf_key)
            if field_map:
                source_keys.append(field_map.source_key)

        return source_keys