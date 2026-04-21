from sqlalchemy import Column, String, Integer, Date, Text
from app.models import Base

class NetflixShow(Base):
    """Модель для хранения данных о фильмах и сериалах Netflix"""
    __tablename__ = "netflix_shows"
    
    show_id = Column(String(50), primary_key=True)  # Внешний ID - строковый
    type = Column(String(50), nullable=False, index=True)  # Movie/TV Show
    title = Column(String(500), nullable=False, index=True)
    director = Column(Text, nullable=True)
    cast = Column(Text, nullable=True)
    country = Column(Text, nullable=True, index=True)
    date_added = Column(Date, nullable=True, index=True)
    release_year = Column(Integer, nullable=False, index=True)
    rating = Column(String(20), nullable=True, index=True)
    duration = Column(String(50), nullable=True)
    listed_in = Column(Text, nullable=True, index=True)  # Категории/жанры
    description = Column(Text, nullable=True)
    
    def __repr__(self):
        return f"<NetflixShow(show_id='{self.show_id}', title='{self.title}', type='{self.type}')>"
