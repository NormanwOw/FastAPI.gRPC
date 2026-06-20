from order_service.src.application.ports.user_service import IUserService
from order_service.src.domain.entities import Order, Product, User

orders: dict[str, list[Order]] = {
    'TestUser': [Order(id=1, number='№0001', products=[Product(id=1, name='Test product')])]
}


class GetOrders:
    def __init__(self, user_service: IUserService) -> None:
        self.user_service = user_service

    async def __call__(self, user_id: int) -> list[Order]:
        user: User = await self.user_service.get_user(user_id)
        return orders.get(user.name, [])
