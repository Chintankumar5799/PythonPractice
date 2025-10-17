from sqlalchemy import Column, Integer, String, Float
from sqlalchemy.orm import declarative_base

Base=declarative_base()

class Product(Base):
    # id:int
    # name: str
    # description: str
    # price: float
    # quantity: int

    __tablename__ = "products"

    id= Column(Integer, primary_key=True, index=True)
    name= Column(String)
    description= Column(String)
    price= Column(Float)
    quantity= Column(Integer)















# from pydantic import BaseModel
#
# class Product(BaseModel):
#     id: int
#     name:str
#     description: str
#     price: float
#     quantity: int
#
#     # def __init__(self, id:int, name:str, description:str, price:float, quantity:int):
#     #     self.id = id
#     #     self.name = name
#     #     self.description = description
#     #     self.price = price
#     #     self.quantity = quantity