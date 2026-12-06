#!/usr/bin/python3
"""City module for AirBnB_clone_v2."""
from os import getenv
from sqlalchemy import Column, String, ForeignKey
from sqlalchemy.orm import relationship
from models.base_model import BaseModel, Base


class City(BaseModel, Base):
    """City class representing a city inside a state."""

    __tablename__ = "cities"
    state_id = Column(String(60), ForeignKey("states.id"), nullable=False)
    name = Column(String(128), nullable=False)

    if getenv("HBNB_TYPE_STORAGE") == "db":
        places = relationship(
            "Place",
            backref="cities",
            cascade="all, delete, delete-orphan"
        )
