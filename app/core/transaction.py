from collections.abc import Iterator
from contextlib import contextmanager

from psycopg.errors import UniqueViolation
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.core.exceptions import ConflictError

DEFAULT_CONFLICT_MESSAGE = "Request conflicts with existing data"


@contextmanager
def transaction(
    db: Session,
    conflict_message: str = DEFAULT_CONFLICT_MESSAGE
) -> Iterator[None]:
    """Commit the block's changes, or roll them all back if anything fails.

    Only a unique-constraint violation (a duplicate) becomes a ConflictError.
    Any other database error is a bug, so it is re-raised and becomes a 500.
    """
    try:
        yield
        db.commit()

    except IntegrityError as error:
        db.rollback()

        if isinstance(error.orig, UniqueViolation):
            raise ConflictError(conflict_message) from error

        raise

    except Exception:
        db.rollback()
        raise
