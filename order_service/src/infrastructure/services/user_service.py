import grpc

from order_service.src.application.ports.user_service import IUserService
from order_service.src.domain.entities import User
from order_service.src.infrastructure.exceptions import (
    UnavailableServiceException,
    UserNotFoundException,
)
from order_service.src.infrastructure.ports.rpc import IRpcClient
from shared.protobuff.user import user_pb2


class UserService(IUserService):
    def __init__(self, client: IRpcClient):
        self.client = client
        self.timeout = 1.0

    async def get_user(self, user_id: int) -> User:
        try:
            user = await self.client.user_client.GetUser(
                user_pb2.GetUserRequest(user_id=user_id),
                timeout=self.timeout,
            )
        except grpc.aio.AioRpcError as e:
            if e.code() == grpc.StatusCode.NOT_FOUND:
                raise UserNotFoundException
            raise UnavailableServiceException
        return User(
            id=user.id,
            name=user.name,
            email=user.email,
        )
