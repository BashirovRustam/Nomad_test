from pydantic import BaseModel
from datetime import date
from typing import Optional, List, Generic, TypeVar

T = TypeVar('T')

class NetflixShowBase(BaseModel):
    type: str
    title: str
    director: Optional[str] = None
    cast: Optional[str] = None
    country: Optional[str] = None
    date_added: Optional[date] = None
    release_year: int
    rating: Optional[str] = None
    duration: Optional[str] = None
    listed_in: Optional[str] = None
    description: Optional[str] = None

class NetflixShow(NetflixShowBase):
    show_id: str
    
    class Config:
        from_attributes = True

class NetflixShowFilter(BaseModel):
    type: Optional[str] = None
    rating: Optional[str] = None
    country: Optional[str] = None
    listed_in: Optional[str] = None
    release_year: Optional[int] = None
    search: Optional[str] = None

class PaginatedResponse(BaseModel, Generic[T]):
    items: List[T]
    total: int
    page: int
    page_size: int
    total_pages: int
