from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from sqlalchemy import or_, and_, func
from typing import Optional, List
from app.db.database import get_db
from app.models.netflix import NetflixShow as NetflixShowModel
from app.models.user import User
from app.schemas.netflix import NetflixShow, NetflixShowFilter, PaginatedResponse
from app.core.deps import get_current_user
import math

router = APIRouter(prefix="/netflix", tags=["netflix"])

@router.get("/shows", response_model=PaginatedResponse[NetflixShow])
def get_shows(
    type: Optional[str] = Query(None, description="Тип: Movie или TV Show"),
    rating: Optional[str] = Query(None, description="Рейтинг"),
    country: Optional[str] = Query(None, description="Страна"),
    listed_in: Optional[str] = Query(None, description="Категория/жанр"),
    release_year: Optional[int] = Query(None, description="Год выпуска"),
    search: Optional[str] = Query(None, description="Поиск по названию"),
    page: int = Query(1, ge=1, description="Номер страницы"),
    page_size: int = Query(20, ge=1, le=100, description="Размер страницы"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Получить список фильмов/сериалов с фильтрацией и пагинацией
    
    Фильтры:
    - type: Movie или TV Show
    - rating: TV-PG, TV-MA, R и т.д.
    - country: страна производства
    - listed_in: категория/жанр
    - release_year: год выпуска
    - search: поиск по названию (частичное совпадение)
    
    Пагинация:
    - page: номер страницы (начиная с 1)
    - page_size: количество записей на странице (1-100)
    """
    # Базовый запрос
    query = db.query(NetflixShowModel)
    
    # Фильтрация по типу
    if type:
        query = query.filter(NetflixShowModel.type == type)
    
    # Фильтрация по рейтингу
    if rating:
        query = query.filter(NetflixShowModel.rating == rating)
    
    # Фильтрация по стране (частичное совпадение)
    if country:
        query = query.filter(NetflixShowModel.country.ilike(f"%{country}%"))
    
    # Фильтрация по категории (частичное совпадение)
    if listed_in:
        query = query.filter(NetflixShowModel.listed_in.ilike(f"%{listed_in}%"))
    
    # Фильтрация по году
    if release_year:
        query = query.filter(NetflixShowModel.release_year == release_year)
    
    # Поиск по названию
    if search:
        query = query.filter(NetflixShowModel.title.ilike(f"%{search}%"))
    
    # Получение общего количества записей
    total = query.count()
    
    # Вычисление общего количества страниц
    total_pages = math.ceil(total / page_size) if total > 0 else 1
    
    # Пагинация
    skip = (page - 1) * page_size
    shows = query.offset(skip).limit(page_size).all()
    
    return PaginatedResponse(
        items=shows,
        total=total,
        page=page,
        page_size=page_size,
        total_pages=total_pages
    )

@router.get("/shows/{show_id}", response_model=NetflixShow)
def get_show(
    show_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Получить информацию о конкретном фильме/сериале по ID"""
    show = db.query(NetflixShowModel).filter(NetflixShowModel.show_id == show_id).first()
    if not show:
        from fastapi import HTTPException, status
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Фильм/сериал не найден"
        )
    return show

@router.get("/filters")
def get_available_filters(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Получить доступные значения для фильтров
    (уникальные типы, рейтинги, страны, категории, годы)
    """
    from sqlalchemy import func
    
    types = [t[0] for t in db.query(NetflixShowModel.type).distinct().all() if t[0]]
    ratings = [r[0] for r in db.query(NetflixShowModel.rating).distinct().all() if r[0]]
    years = sorted([y[0] for y in db.query(NetflixShowModel.release_year).distinct().all() if y[0]])
    
    # Получаем уникальные страны (разбиваем по запятой)
    countries = set()
    for show in db.query(NetflixShowModel.country).filter(NetflixShowModel.country != "").all():
        if show.country:
            for country in show.country.split(','):
                countries.add(country.strip())
    countries_list = sorted(list(countries))
    
    # Получаем уникальные категории (разбиваем по запятой)
    categories = set()
    for show in db.query(NetflixShowModel.listed_in).filter(NetflixShowModel.listed_in != "").all():
        if show.listed_in:
            for category in show.listed_in.split(','):
                categories.add(category.strip())
    categories_list = sorted(list(categories))
    
    return {
        "types": types,
        "ratings": ratings,
        "years": years,
        "countries": countries_list[:50],  # Ограничиваем для производительности
        "categories": categories_list[:50]
    }
