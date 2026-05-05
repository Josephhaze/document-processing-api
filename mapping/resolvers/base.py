# mapping/resolvers/base.py

from abc import ABC, abstractmethod


class FieldResolver(ABC):
    """
    Contract: Given a field's source key and the available data,
    produce the final value for that PDF field.
    """

    @abstractmethod
    def resolve(
        self,
        source_key: str,
        data: dict[str, str],
        config: dict | None = None,
    ) -> str | None:
        """
        Args:
            source_key: the key in the data dict (e.g., "full_name")
            data: the merged data from DataOrchestrator
                  (e.g., {"full_name": "Ahmad Ali", "dob": "1990-05-15"})
            config: optional extra config from the YAML schema
                    (e.g., {"method": "age_from_dob"} or {"format": "alpha_3"})

        Returns:
            The final string value to inject into the PDF field.
            None if the value cannot be resolved.
        """
        ...