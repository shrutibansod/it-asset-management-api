class DomainError(Exception):
    """Base for expected business-rule failures"""


class NotFoundError(DomainError):
    pass


class ConflictError(DomainError):
    pass
