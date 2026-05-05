import asyncio
from application import CaseInput
from domain.models import BankCode, ProductClassification, ProfileType
from stubs.dependencies import build_pipeline


async def main():
    pipeline = build_pipeline()

    case_input = CaseInput(
        case_id="TEST-001",
        applicant_id="APP-001",
        bank=BankCode.DIB,
        product=ProductClassification.CONVENTIONAL,
        profile_type=ProfileType.SALARIED_RESIDENT,
    )

    result = await pipeline.execute(case_input)

    print(f"\n=== PROCESSING RESULT ===")
    print(f"Case ID:     {result.case_id}")
    print(f"Total forms: {result.total_forms}")
    print(f"Filled:      {result.filled}")
    print(f"Flagged:     {result.flagged}")
    print(f"Errors:      {result.errors}")

    for form in result.forms:
        print(f"\n  Form: {form.form_id}")
        print(f"  Status: {form.status}")
        if form.message:
            print(f"  Message: {form.message}")


asyncio.run(main())