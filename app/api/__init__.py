from app.api.auth import router as auth_router
from app.api.netflix import router as netflix_router
from app.api.pages import router as pages_router

__all__ = ["auth_router", "netflix_router", "pages_router"]