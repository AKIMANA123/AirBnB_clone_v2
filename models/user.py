#!/usr/bin/python3
"""User module for AirBnB_clone_v2."""
from os import getenv
from sqlalchemy import Column, String
from sqlalchemy.orm import relationship
from models.base_model import BaseModel, Base


class User(BaseModel, Base):
    """User class representing an application user."""

    __tablename__ = "users"
    email = Column(String(128), nullable=False)
    password = Column(String(128), nullable=False)
    first_name = Column(String(128), nullable=True)
    last_name = Column(String(128), nullable=True)

    if getenv("HBNB_TYPE_STORAGE") == "db":
        places = relationship(
            "Place",
            backref="user",
            cascade="all, delete, delete-orphan"
        )
        reviews = relationship(
            "Review",
            backref="user",
            cascade="all, delete, delete-orphan"
        )
