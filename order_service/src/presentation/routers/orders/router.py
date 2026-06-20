from typing import Annotated

from fastapi import APIRouter, Depends

from order_service.src.application.use_cases.get_orders import GetOrders
from order_service.src.domain.entities import Order
from order_service.src.presentation.dependencies.users_dependencies import UsersDependencies

router = APIRouter(
    prefix='/api/v1/users',
    tags=['Users'],
)


@router.get('/{user_id}/orders')
async def get_user_orders(
    user_id: int,
    get_orders: Annotated[GetOrders, Depends(UsersDependencies.get_orders)],
) -> list[Order]:
    return await get_orders(user_id)
