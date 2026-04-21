from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from app.api import auth, netflix, pages
from app.db.database import init_db

app = FastAPI(
    title="Netflix Movies API",
    description="API для поиска и фильтрации фильмов и сериалов Netflix",
    version="1.0.0"
)

# Подключение роутеров
app.include_router(auth.router)
app.include_router(netflix.router)
app.include_router(pages.router)

# Статические файлы для веб-интерфейса
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.on_event("startup")
async def startup_event():
    """Инициализация базы данных при запуске"""
    init_db()

@app.get("/")
async def root():
    """Корневой endpoint"""
    return {
        "message": "Netflix Movies API",
        "docs": "/docs",
        "auth": "/auth/login"
    }

@app.get("/health")
async def health_check():
    """Проверка здоровья приложения"""
    return {"status": "healthy"}
