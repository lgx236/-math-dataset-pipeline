"""API Routes - API 路由"""

from .health import router as health_router
from .problems import router as problems_router
from .conditions import router as conditions_router
from .solutions import router as solutions_router
from .experiences import router as experiences_router
from .reasonings import router as reasonings_router
from .properties import router as properties_router

__all__ = [
    "health_router",
    "problems_router",
    "conditions_router",
    "solutions_router",
    "experiences_router",
    "reasonings_router",
    "properties_router",
]
