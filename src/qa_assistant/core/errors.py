class DomainError(Exception):
    """Base domain error."""

    code = "domain_error"


class ValidationError(DomainError):
    code = "validation_error"


class ProviderError(DomainError):
    code = "provider_error"


class NotFoundError(DomainError):
    code = "not_found"

