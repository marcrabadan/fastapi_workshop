from fastapi import APIRouter
from slice_architecture.api.v2.todos import handlers

router = APIRouter(prefix="/todos", tags=["todos-v2"])
router.include_router(handlers.router, prefix="", tags=["todos-v2"])
