import yaml
from pathlib import Path
from application import ProcessingPipeline
from domain.services import ManifestBuilder, DataOrchestrator
from mapping import MappingLoader, MappingRegistry
from mapping.strategies import DibMappingStrategy
from .stub_infosheet_source import StubInfosheetSource
from .stub_document_source import StubDocumentSource
from .stub_salesforce_source import StubSalesForceSource
from .stub_form_repository import StubFormRepository
from infrastructure.pdf import PDFFieldReader, PDFFieldWriter


def build_pipeline() -> ProcessingPipeline:

    with open(Path("config/form_registry.yaml")) as f:
        form_registry = yaml.safe_load(f)

    # defining form manifestor
    manifest_builder = ManifestBuilder(form_registry)

    loader = MappingLoader()

    dib_conventional_maps = loader.load("dib", "conventional")
    dib_islamic_maps = loader.load("dib", "islamic")

    registry = MappingRegistry()

    registry.register("dib", "conventional", DibMappingStrategy(dib_conventional_maps))
    registry.register("dib", "islamic", DibMappingStrategy(dib_islamic_maps))

    data_orchestrator = DataOrchestrator(
        document_source= StubDocumentSource(),
        info_sheet_source= StubInfosheetSource(),
        salesforce_source = StubSalesForceSource(),
    )

    return ProcessingPipeline(
        manifest_builder = manifest_builder,
        form_repository= StubFormRepository(),
        data_orchestrator = data_orchestrator,
        mapping_registry = registry,
        field_reader = PDFFieldReader(),
        field_writer= PDFFieldWriter(),
    )
