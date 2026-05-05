# mapping/resolvers/conditional.py

from .base import FieldResolver


class ConditionalResolver(FieldResolver):
    """
    Resolves fields that require conditional logic based on bank rules.

    YAML example:
        - pdf_field_key: "Country_of_Residence"
          source_key: "country_of_residence"
          resolver_type: "conditional"
          resolver_config:
            format: "alpha_3"

    What happens:
        data = {"country_of_residence": "AE"}
        resolve("country_of_residence", data, {"format": "alpha_3"}) → "ARE"

    Another bank might want alpha_2:
        resolve("country_of_residence", data, {"format": "alpha_2"}) → "AE"
    """

    # Country code lookup (subset for example)
    ALPHA_2_TO_3 = {
        "AE": "ARE", "US": "USA", "GB": "GBR", "IN": "IND",
        "PK": "PAK", "EG": "EGY", "SA": "SAU", "JO": "JOR",
    }

    def resolve(self, source_key, data, config=None) -> str | None:
        value = data.get(source_key)
        if value is None:
            return None

        if not config:
            return value

        # Country format conversion
        if config.get("format") == "alpha_3":
            return self.ALPHA_2_TO_3.get(value.upper(), value)

        if config.get("format") == "alpha_2":
            return value[:2].upper()

        # Yes/No conversion (some banks want "Yes"/"No", others "Y"/"N")
        if config.get("format") == "yes_no":
            return "Yes" if value.lower() in ("true", "1", "yes", "y") else "No"

        if config.get("format") == "y_n":
            return "Y" if value.lower() in ("true", "1", "yes", "y") else "N"

        # Date format conversion
        if config.get("format") == "dd/mm/yyyy":
            return self._reformat_date(value, "%d/%m/%Y")

        if config.get("format") == "mm-dd-yyyy":
            return self._reformat_date(value, "%m-%d-%Y")

        return value