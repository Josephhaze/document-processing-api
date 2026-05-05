# mapping/resolvers/direct.py

from .base import FieldResolver


class DirectResolver(FieldResolver):
    """
    Simplest resolver: look up the key in data, return the value as-is.

    YAML example:
        - pdf_field_key: "Full_Name"
          source_key: "full_name"
          resolver_type: "direct"

    What happens:
        data = {"full_name": "Ahmad Ali", ...}
        resolve("full_name", data) → "Ahmad Ali"
    """

    def resolve(self, source_key, data, config=None) -> str | None:
        return data.get(source_key)