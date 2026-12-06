#!/usr/bin/python3
"""State module for AirBnB_clone_v2."""
from os import getenv
from sqlalchemy import Column, String
from sqlalchemy.orm import relationship
from models.base_model import BaseModel, Base


class State(BaseModel, Base):
    """State class representing a geographical state."""

    __tablename__ = "states"
    name = Column(String(128), nullable=False)

    if getenv("HBNB_TYPE_STORAGE") == "db":
        cities = relationship(
            "City",
            backref="state",
            cascade="all, delete, delete-orphan"
        )
    else:
        @property
        def cities(self):
            """Return list of City instances with state_id == self.id."""
            from models import storage
            from models.city import City
            return [
                city for city in storage.all(City).values()
                if city.state_id == self.id
            ]
