from fastapi import APIRouter
from routers.task import router as task_router
from routers.login import router as login_router
from routers.admin import router as admin_router

router = APIRouter()

router.include_router(task_router)
router.include_router(login_router)
router.include_router(admin_router)