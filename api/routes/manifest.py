from fastapi import APIRouter, Depends
from application import ManifestRequest, ManifestResponse
from domain.models import Case, ProfileType, BankCode, ProductClassification
from domain.services import ManifestBuilder
from dependencies import get_manifest_builder


router = APIRouter()


@router.post("/manifest", response_model=ManifestResponse, status_code=200)
async def manifest(
        request: ManifestRequest,
        manifest_builder: ManifestBuilder = Depends(get_manifest_builder)
) -> ManifestResponse:
    case = Case(
        case_id=request.case_id,
        applicant_id="1224",
        profile_type=ProfileType("salaried_resident"),
        bank=BankCode("dib"),
        product=ProductClassification("conventional"),
    )

    required_forms = manifest_builder.build(case)

    return ManifestResponse(
        case=case,
        total_forms=len(required_forms.form_ids),
        form_ids=required_forms.form_ids,
    )
