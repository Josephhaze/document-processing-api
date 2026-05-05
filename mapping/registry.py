# mapping/registry.py

from domain.exceptions import FieldMappingNotFoundError
from .strategies.base import BaseMappingStrategy


class MappingRegistry:
    """
    Central registry that maps (bank, product) → MappingStrategy.

    The pipeline calls:
        strategy = registry.get_strategy("dib", "conventional")
        filled = strategy.map(field_keys, data)
    """

    def __init__(self):
        self._strategies: dict[tuple[str, str], BaseMappingStrategy] = {}

    def register(
            self, bank: str, product: str, strategy: BaseMappingStrategy
    ) -> None:
        """Register a strategy for a bank+product combination."""
        self._strategies[(bank, product)] = strategy

    def get_strategy(self, bank: str, product: str) -> BaseMappingStrategy:
        """
        Look up the strategy for a bank+product.

        Raises:
            FieldMappingNotFoundError if no strategy is registered.
        """
        key = (bank, product)
        if key not in self._strategies:
            raise FieldMappingNotFoundError(
                f"No mapping strategy registered for {bank}/{product}"
            )
        return self._strategies[key]