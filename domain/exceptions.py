# domain/exceptions.py


class DomainError(Exception):
    """
    Base class for all business errors.

    Every domain exception inherits from this.
    This lets the API layer catch ALL business errors
    in one place if needed:
        except DomainError as e:
            return error_response(e)
    """
    pass


class FormConfigNotFoundError(DomainError):
    """
    No forms configured for this Bank + Product + Profile combination.

    Raised by: ManifestBuilder
    When: config lookup finds no matching entry

    Example: Someone passes bank="xyz" that doesn't exist in YAML
    """
    pass


class VersionMismatchError(DomainError):
    """
    A bank has updated their PDF form since last known version.

    Raised by: VersionGuard (or used as context by it)
    When: SHA-256 hash of fetched PDF differs from stored hash

    Example: DIB silently updated their application form
    """
    pass


class SourceUnavailableError(DomainError):
    """
    A data source could not be reached.

    Raised by: DataOrchestrator (optionally — currently it skips failed sources)
    When: All three sources fail, or a critical source is down

    Example: Salesforce API is down during data fetch
    """
    pass


class FieldMappingNotFoundError(DomainError):
    """
    No mapping strategy exists for this Bank + Product combination.

    Raised by: MappingRegistry
    When: strategy lookup fails

    Example: A new bank was added to form_registry.yaml
             but nobody created its mapping strategy yet
    """
    pass


class FormNotFoundError(DomainError):
    """
    The requested PDF form does not exist in the repository.

    Raised by: FormRepository adapter (BrokerHubClient)
    When: Broker Hub returns 404 for a form_id

    Example: form_id in config points to a deleted/renamed form
    """
    pass