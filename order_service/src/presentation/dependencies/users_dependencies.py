from order_service.src.application.use_cases.get_orders import GetOrders
from order_service.src.config import grpc_channel
from order_service.src.infrastructure.clients.grpc_client import RpcClient
from order_service.src.infrastructure.services.user_service import UserService


class UsersDependencies:
    user_service = UserService(RpcClient(grpc_channel))

    @classmethod
    def get_orders(cls) -> GetOrders:
        return GetOrders(cls.user_service)
