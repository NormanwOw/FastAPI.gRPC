from abc import ABC, abstractmethod

from order_service.src.domain.entities import User


class IUserService(ABC):
    @abstractmethod
    async def get_user(self, user_id: int) -> User:
        raise NotImplementedError
