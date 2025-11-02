from database import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, Integer, DateTime, ForeignKey, DECIMAL, Boolean, Enum, Text
from typing import Optional, List
from datetime import datetime
from enum import Enum as PyEnum
from sqlalchemy.ext.declarative import declarative_base

class StatusChoices(str, PyEnum):
    gold = 'gold'
    silver = 'silver'
    bronze = 'bronze'
    simple = 'simple'





class UserProfile(Base):
    __tablename__ = 'userprofile'
    id:  Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    first_name: Mapped[str] = mapped_column(String(32))
    last_name: Mapped[str] = mapped_column(String(32))
    username: Mapped[str] = mapped_column(String, unique=True)
    email: Mapped[str] = mapped_column(String, unique=True)
    age: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    phone_number: Mapped[str | None] = mapped_column(String, nullable=True)
    created_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    status: Mapped[StatusChoices] = mapped_column(Enum(StatusChoices), default=StatusChoices.simple)
    user_product:Mapped[List['Product']] = relationship('Product', back_populates='owner',
                                                        cascade='all, delete-orphan')



class Category(Base):
    __tablename__ = "categories"


    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    category_name: Mapped[str] = mapped_column(String(32), unique=True)
    category_product: Mapped[List['Product']] = relationship('Product', back_populates='category',
                                                          cascade='all, delete-orphan')

class Product(Base):
    __tablename__ = "products"

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    product_name: Mapped[str] = mapped_column(String(32),)
    category_id: Mapped[int] = mapped_column(Integer, ForeignKey('categories.id'))
    category: Mapped[str] = mapped_column(String, unique=True)
    price: Mapped[float] = mapped_column(DECIMAL (10, 2))
    description: Mapped[str] = mapped_column(Text)
    date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    active: Mapped[bool] = mapped_column(Boolean, default=False)
    product_video: Mapped[str] = mapped_column(String)
    owner_id: Mapped[int] = mapped_column(Integer, ForeignKey('userprofile.id'))
    owner: Mapped[UserProfile] = relationship(UserProfile, back_populates= 'user_product')
    product_rating: Mapped[List['Product']] = relationship('Rating', back_populates='product')
    user_rating: Mapped[List['Rating']] = relationship('Rating', back_populates='product',
        cascade='all, delete-orphan')




class Rating(Base):
    __tablename__ = "ratings"
    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    product_id: Mapped[int] = mapped_column(Integer, ForeignKey('products.id'))
    product: Mapped[Product] = relationship(Product, back_populates='product_ratings')
    user_id: Mapped[int] = mapped_column(Integer, ForeignKey('userprofile.id'))
    user: Mapped[UserProfile] = relationship(UserProfile, back_populates='user_ratings')
    stars: Mapped[int] = mapped_column(Integer, nullable=True)
    comments: Mapped[List[Text]] = mapped_column(Text, nullable=True)

