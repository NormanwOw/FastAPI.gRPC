from grpc.aio import Channel

from order_service.src.infrastructure.ports.rpc import IRpcClient
from shared.protobuff.user import user_pb2_grpc


class RpcClient(IRpcClient):
    def __init__(self, channel: Channel):
        self.channel = channel

    @property
    def user_client(self) -> user_pb2_grpc.UserServiceStub:
        return user_pb2_grpc.UserServiceStub(self.channel)
