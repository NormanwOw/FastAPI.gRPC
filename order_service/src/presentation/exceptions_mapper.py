from fastapi import HTTPException

from order_service.src.infrastructure.exceptions import (
    UnavailableServiceException,
    UserNotFoundException,
)

exceptions_mapper = {
    UnavailableServiceException: HTTPException(status_code=500, detail='Unavailable service'),
    UserNotFoundException: HTTPException(status_code=404, detail='User not found'),
}
