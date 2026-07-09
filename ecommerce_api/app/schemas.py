from pydantic import BaseModel, ConfigDict
from typing import List

class ProductOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id:int
    name:str
    price:float
    stock:int
    category_id:int

class ProductCreate(BaseModel):
    name:str
    price:float
    stock:int
    category_id:int

class OrderItemCreate(BaseModel):
    product_id:int
    quantity:int

class OrderCreate(BaseModel):
    customer_id:int
    items:List[OrderItemCreate]

class OrderItemOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id:int
    product_id:int
    quantity:int
    unit_price:float

class OrderOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    customer_id: int
    status:str
    items: List[OrderItemOut]