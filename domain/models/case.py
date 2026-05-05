from dataclasses import dataclass
from .enums import ProfileType, ProductClassification, BankCode


@dataclass
class Case:
    """
    Represents one mortgage application case.
    This is the primary input that drives the entire processing pipeline.
    """
    case_id: str
    profile_type: ProfileType
    bank: BankCode
    product: ProductClassification
    applicant_id: str

    @property
    def config_key(self) -> tuple[str, str, str]:
        """
        Unique key used to look up which forms are needed
        and which mapping strategy to use.
        """
        return self.bank.value, self.product.value, self.profile_type.value
