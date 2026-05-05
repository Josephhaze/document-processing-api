from pydantic import BaseModel
from domain.models import ProfileType, ProductClassification, BankCode, Case


class CaseInput(BaseModel):
    """
    What the API receives from the Credit Analyst.
    This is the ENTRY POINT to the entire system.
    """
    case_id: str
    applicant_id: str
    profile_type: ProfileType
    bank: BankCode
    product: ProductClassification


class FormResult(BaseModel):
    """Result of processing a single PDF form."""
    form_id: str
    status: str       # "filled", "flagged", "error"
    message: str = ""
    pdf_bytes: bytes | None = None


class ProcessingResult(BaseModel):
    """Final output of the entire pipeline."""
    case_id: str
    total_forms: int # Total number of forms
    filled: int # Total number of forms filled
    flagged: int # Total number of forms gets flagged
    errors: int # Total number of forms has errors
    forms: list[FormResult]

class ManifestRequest(BaseModel):
    """Request for manifest."""
    case_id: str

class ManifestResponse(BaseModel):
    case: Case
    total_forms: int
    form_ids: list[str]