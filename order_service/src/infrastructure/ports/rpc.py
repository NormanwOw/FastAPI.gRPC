from abc import ABC

from shared.protobuff.user import user_pb2_grpc


class IRpcClient(ABC):
    @property
    def user_client(self) -> user_pb2_grpc.UserServiceStub:
        raise NotImplementedError
