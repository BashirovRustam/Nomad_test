from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

from app.models.netflix import NetflixShow
from app.models.user import User

__all__ = ["NetflixShow", "User", "Base"]