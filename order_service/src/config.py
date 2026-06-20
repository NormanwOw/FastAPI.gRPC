import grpc
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file='.env', env_file_encoding='utf-8')

    GRPC_HOST: str = 'localhost'
    GRPC_PORT: int = 50051


settings = Settings()

grpc_channel = grpc.aio.insecure_channel(
    f'{settings.GRPC_HOST}:{settings.GRPC_PORT}',
    options=[
        ('grpc.keepalive_time_ms', 10000),
    ],
)
