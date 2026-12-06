#!/usr/bin/python3
"""BaseModel module for AirBnB_clone_v2."""
import uuid
from datetime import datetime
from sqlalchemy import Column, String, DateTime
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()


class BaseModel:
    """Base class for all AirBnB models."""

    id = Column(String(60), unique=True, nullable=False, primary_key=True)
    created_at = Column(DateTime, nullable=False, default=datetime.utcnow)
    updated_at = Column(DateTime, nullable=False, default=datetime.utcnow)

    def __init__(self, *args, **kwargs):
        """Instantiate a BaseModel instance."""
        if kwargs:
            for key, value in kwargs.items():
                if key == "__class__":
                    continue
                if key in ("created_at", "updated_at") and isinstance(value, str):
                    value = datetime.fromisoformat(value)
                setattr(self, key, value)
            if not getattr(self, "id", None):
                self.id = str(uuid.uuid4())
            now = datetime.utcnow()
            if not getattr(self, "created_at", None):
                self.created_at = now
            if not getattr(self, "updated_at", None):
                self.updated_at = now
        else:
            self.id = str(uuid.uuid4())
            self.created_at = datetime.utcnow()
            self.updated_at = datetime.utcnow()

    def __str__(self):
        """Return string representation of BaseModel."""
        d = self.__dict__.copy()
        d.pop("_sa_instance_state", None)
        return "[{}] ({}) {}".format(type(self).__name__, self.id, d)

    def save(self):
        """Update updated_at and save instance to storage."""
        from models import storage
        self.updated_at = datetime.utcnow()
        storage.new(self)
        storage.save()

    def to_dict(self):
        """Return dictionary representation without _sa_instance_state."""
        result = self.__dict__.copy()
        result.pop("_sa_instance_state", None)
        result["__class__"] = type(self).__name__
        if isinstance(self.created_at, datetime):
            result["created_at"] = self.created_at.isoformat()
        if isinstance(self.updated_at, datetime):
            result["updated_at"] = self.updated_at.isoformat()
        return result

    def delete(self):
        """Delete current instance from storage."""
        from models import storage
        storage.delete(self)
