from fastapi import APIRouter
from fastapi.responses import HTMLResponse
from fastapi import Request

router = APIRouter()

@router.get("/", response_class=HTMLResponse)
async def read_root():
    """Главная страница с веб-интерфейсом"""
    with open("app/templates/index.html", "r", encoding="utf-8") as f:
        return f.read()
