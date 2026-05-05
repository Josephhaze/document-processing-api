# domain/services/manifest_builder.py

from domain.models import Case, FormManifest
from domain.exceptions import FormConfigNotFoundError


class ManifestBuilder:
    """
    Given a Case, determine which PDF forms are required.

    This is pure lookup logic. No HTTP calls, no database queries,
    no side effects. Just: input parameters → list of form IDs.
    """

    def __init__(self, config: dict):
        """
        Args:
            config: The form registry loaded from YAML.
                    Structure: {bank: {product: {profile: [form_ids]}}}
        """
        self._registry = config

    def build(self, case: Case) -> FormManifest:
        """
        Look up the required forms for this case's combination
        of bank + product + profile type.

        Example:
            Case(bank=DIB, product=CONVENTIONAL, profile=SALARIED_RESIDENT)
            → FormManifest(form_ids=["dib_app_form_v3", "dib_salary_cert"])
        """

        # Navigate the nested config: bank → product → profile
        bank_config = self._registry.get(case.bank.value)
        if not bank_config:
            raise FormConfigNotFoundError(
                f"No forms configured for bank: {case.bank.value}"
            )

        product_config = bank_config.get(case.product.value)
        if not product_config:
            raise FormConfigNotFoundError(
                f"No forms for {case.bank.value}/{case.product.value}"
            )

        form_ids = product_config.get(case.profile_type.value)
        if not form_ids:
            raise FormConfigNotFoundError(
                f"No forms for {case.bank.value}/{case.product.value}"
                f"/{case.profile_type.value}"
            )

        return FormManifest(case_id=case.case_id, form_ids=form_ids)