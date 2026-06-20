from contextlib import asynccontextmanager
from typing import AsyncIterator, Awaitable, Callable

from fastapi import FastAPI, Request, Response
from fastapi.responses import JSONResponse
from starlette.middleware.base import BaseHTTPMiddleware

from order_service.src.config import grpc_channel
from order_service.src.presentation.exceptions_mapper import exceptions_mapper
from order_service.src.presentation.routers.orders.router import router as orders_router


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    yield
    await grpc_channel.close()


app = FastAPI(title='Order Service', version='0.0.1', lifespan=lifespan)


class LoggingMiddleware(BaseHTTPMiddleware):
    async def dispatch(
        self, request: Request, call_next: Callable[[Request], Awaitable[Response]]
    ) -> Response:
        try:
            response: Response = await call_next(request)
            return response
        except tuple(exceptions_mapper.keys()) as ex:
            http_exc = exceptions_mapper[type(ex)]
            return JSONResponse(
                status_code=http_exc.status_code, content={'detail': http_exc.detail}
            )
        except Exception:
            raise


app.add_middleware(LoggingMiddleware)

app.include_router(orders_router)
