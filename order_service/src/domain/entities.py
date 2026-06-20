from pydantic import BaseModel


class NameID(BaseModel):
    id: int
    name: str


class User(NameID):
    email: str


class Product(NameID):
    pass


class Order(BaseModel):
    id: int
    number: str
    products: list[Product]
