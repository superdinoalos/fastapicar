from datetime import datetime
from typing import Optional
from pydantic import BaseModel, EmailStr, Field
from models import StatusChoices


class UserProfileSchema(BaseModel):
    id:int
    first_name:str
    last_name:str
    user_name:str
    email:EmailStr
    age:Optional[int]
    phone_number:str
    created_at:Optional[str]
    status:StatusChoices


    class Config:
        form_attribute = True


class CategorySchema(BaseModel):
    id:int
    category_name:str

    class Config:
        form_attribute = True


class ProductSchema(BaseModel):

    product_name:str
    category_id:int
    category:str
    price:float
    description:str
    date:datetime
    active:bool
    product_video:str
    owner_id:int

    class Config:
        form_attribute = True


class RatingSchema(BaseModel):
    id:int
    Product_id:int
    user_id:int
    stars:int =  Field(None, gt=0, lt=5)
    comment: str | None = None


