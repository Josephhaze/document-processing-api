# mapping/resolvers/computed.py

from .base import FieldResolver


class ComputedResolver(FieldResolver):
    """
    Resolves fields that require calculation from source data.

    YAML example:
        - pdf_field_key: "Applicant_Age"
          source_key: "date_of_birth"
          resolver_type: "computed"
          resolver_config:
            method: "age_from_dob"

    What happens:
        data = {"date_of_birth": "1990-05-15"}
        resolve("date_of_birth", data, {"method": "age_from_dob"}) → "35"
    """

    def resolve(self, source_key, data, config=None) -> str | None:
        value = data.get(source_key)
        if value is None:
            return None

        method = config.get("method") if config else None

        if method == "age_from_dob":
            return self._calculate_age(value)

        if method == "full_name_from_parts":
            # Combine first + middle + last
            first = data.get("first_name", "")
            middle = data.get("middle_name", "")
            last = data.get("last_name", "")
            return f"{first} {middle} {last}".strip()

        if method == "monthly_from_annual":
            try:
                annual = float(value)
                return str(round(annual / 12, 2))
            except ValueError:
                return None

        # Unknown method — return raw value as fallback
        return value