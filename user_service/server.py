import asyncio
from asyncio import CancelledError
from typing import Any

import grpc
from grpc.aio import ServicerContext

from shared.protobuff.user import user_pb2, user_pb2_grpc

users: dict[int, dict[str, Any]] = {
    1: {
        'id': 1,
        'name': 'TestUser',
        'email': 'user@example.com',
    }
}


class UserService(user_pb2_grpc.UserServiceServicer):
    async def GetUser(
        self,
        request: user_pb2.GetUserRequest,
        context: ServicerContext[user_pb2.GetUserRequest, user_pb2.GetUserResponse],
    ) -> user_pb2.GetUserResponse | None:
        user = users.get(request.user_id)

        if not user:
            await context.abort(grpc.StatusCode.NOT_FOUND, 'User not found')
            return None

        return user_pb2.GetUserResponse(**user)


async def serve() -> None:
    server = grpc.aio.server()
    user_pb2_grpc.add_UserServiceServicer_to_server(UserService(), server)
    server.add_insecure_port('[::]:50051')
    await server.start()
    print('gRPC server started on :50051')
    try:
        await server.wait_for_termination()
    except CancelledError:
        pass


if __name__ == '__main__':
    asyncio.run(serve())
