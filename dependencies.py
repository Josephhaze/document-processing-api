import yaml
from pathlib import Path
from functools import lru_cache
from domain.services import ManifestBuilder

@lru_cache(maxsize=1)
def get_manifest_builder() -> ManifestBuilder:
    with open(Path("config/form_registry.yaml")) as f:
        form_registry = yaml.safe_load(f)

    manifest_builder = ManifestBuilder(form_registry)
    return manifest_builder

