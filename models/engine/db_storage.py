#!/usr/bin/python3
"""DBStorage engine module using SQLAlchemy."""
from os import getenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, scoped_session
from models.base_model import Base
from models.user import User
from models.state import State
from models.city import City
from models.amenity import Amenity
from models.place import Place
from models.review import Review


class DBStorage:
    """Database storage engine backed by MySQL and SQLAlchemy."""

    __engine = None
    __session = None

    def __init__(self):
        """Initialize DBStorage engine and drop tables in test env."""
        user = getenv("HBNB_MYSQL_USER")
        pwd = getenv("HBNB_MYSQL_PWD")
        host = getenv("HBNB_MYSQL_HOST", "localhost")
        db = getenv("HBNB_MYSQL_DB")
        env = getenv("HBNB_ENV")

        self.__engine = create_engine(
            f"mysql+mysqldb://{user}:{pwd}@{host}/{db}",
            pool_pre_ping=True
        )

        if env == "test":
            Base.metadata.drop_all(self.__engine)

    def all(self, cls=None):
        """Query objects from current DB session and return dict."""
        classes = [User, State, City, Amenity, Place, Review]
        result = {}

        if cls is not None:
            target_cls = cls
            if isinstance(cls, str):
                cls_map = {c.__name__: c for c in classes}
                target_cls = cls_map.get(cls)
            if target_cls is not None:
                for obj in self.__session.query(target_cls).all():
                    result[f"{type(obj).__name__}.{obj.id}"] = obj
        else:
            for model_cls in classes:
                for obj in self.__session.query(model_cls).all():
                    result[f"{type(obj).__name__}.{obj.id}"] = obj

        return result

    def new(self, obj):
        """Add obj to current database session."""
        if obj is not None:
            self.__session.add(obj)

    def save(self):
        """Commit all changes of the current database session."""
        self.__session.commit()

    def delete(self, obj=None):
        """Delete obj from current database session if not None."""
        if obj is not None:
            self.__session.delete(obj)

    def reload(self):
        """Create all tables and initialize thread-safe session."""
        Base.metadata.create_all(self.__engine)
        session_factory = sessionmaker(
            bind=self.__engine,
            expire_on_commit=False
        )
        Session = scoped_session(session_factory)
        self.__session = Session()
