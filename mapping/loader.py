# mapping/loader.py

import yaml
from pathlib import Path
from domain.models import FieldMap, ResolverType


class MappingLoader:
    """
    Reads YAML schema files and produces lists of FieldMap objects.
    """

    def __init__(self, schemas_dir: str = "mapping/schemas"):
        self._schemas_dir = Path(schemas_dir)

    def load(self, bank: str, product: str) -> list[FieldMap]:
        """
        Load the YAML schema for a bank+product combination.

        Args:
            bank: "dib", "enbd", "adcb"
            product: "conventional", "islamic"

        Returns:
            List of FieldMap objects parsed from the YAML file.
        """
        filename = f"{bank}_{product}.yaml"
        filepath = self._schemas_dir / filename

        if not filepath.exists():
            raise FileNotFoundError(
                f"No mapping schema found: {filepath}"
            )

        with open(filepath) as f:
            raw = yaml.safe_load(f)

        field_maps = []
        for entry in raw.get("fields", []):
            field_maps.append(
                FieldMap(
                    pdf_field_key=entry["pdf_field_key"],
                    source_key=entry["source_key"],
                    resolver_type=ResolverType(entry["resolver_type"]),
                )
            )

        return field_maps