from domain.models import Case
from domain.services.manifest_builder import ManifestBuilder
from domain.services.data_orchestrator import DataOrchestrator
# from domain.services.version_guard import VersionGuard
from domain.ports import FormRepository, PdfFieldReader, PdfFieldWriter
from mapping.registry import MappingRegistry
from domain.exceptions import DomainError
from .dtos import CaseInput, FormResult, ProcessingResult


class ProcessingPipeline:
    """
    Orchestrates the complete form-processing workflow.

    This class contains NO business logic.
    It only defines the SEQUENCE in which services are called.
    """

    def __init__(
            self,
            manifest_builder: ManifestBuilder,
            form_repository: FormRepository,
            # version_guard: VersionGuard,
            field_reader: PdfFieldReader,
            data_orchestrator: DataOrchestrator,
            mapping_registry: MappingRegistry,
            field_writer: PdfFieldWriter,
    ):
        self._manifest_builder = manifest_builder
        self._form_repository = form_repository
        # self._version_guard = version_guard
        self._field_reader = field_reader
        self._data_orchestrator = data_orchestrator
        self._mapping_registry = mapping_registry
        self._field_writer = field_writer

    async def execute(self, input: CaseInput) -> ProcessingResult:

        # ── STEP 1: Convert DTO to domain model ──
        case = Case(
            case_id=input.case_id,
            applicant_id=input.applicant_id,
            profile_type=input.profile_type,
            bank=input.bank,
            product=input.product,
        )

        # ── STEP 2: Determine which forms are needed ──
        manifest = self._manifest_builder.build(case)

        # ── STEP 3: Process each form ──
        results: list[FormResult] = []

        for form_id in manifest.form_ids:
            result = await self._process_single_form(case, form_id)
            results.append(result)

        # ── STEP 4: Build final result ──
        return ProcessingResult(
            case_id=case.case_id,
            total_forms=len(results),
            filled=sum(1 for r in results if r.status == "filled"),
            flagged=sum(1 for r in results if r.status == "flagged"),
            errors=sum(1 for r in results if r.status == "error"),
            forms=results,
        )

    async def _process_single_form(self, case: Case, form_id: str) -> FormResult:
        """Process one PDF form through the full pipeline."""

        try:
            pdf_bytes = await self._form_repository.fetch(form_id)

            # is_safe = await self._version_guard.check(form_id, pdf_bytes)
            # if not is_safe:
            #     return FormResult(
            #         form_id=form_id,
            #         status="flagged",
            #         message="Form version changed. Flagged for manual review.",
            #     )

            field_keys = self._field_reader.extract_field_keys(pdf_bytes)

            strategy = self._mapping_registry.get_strategy(
                case.bank.value, case.product.value
            )

            source_keys = strategy.get_source_keys(field_keys)

            data = await self._data_orchestrator.resolve(case.case_id, source_keys)

            filled_values = strategy.map(field_keys, data)

            filled_pdf = self._field_writer.fill_fields(pdf_bytes, filled_values, form_id)

            return FormResult(
                form_id=form_id,
                status="filled",
                pdf_bytes=filled_pdf,
            )

        except DomainError as e:
            return FormResult(
                form_id=form_id,
                status="error",
                message=str(e),
            )

        except Exception as e:
            return FormResult(
                form_id=form_id,
                status="error",
                message=f"Unexpected error: {str(e)}",
            )
