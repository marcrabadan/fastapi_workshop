from fastapi import APIRouter
from slice_architecture.api.v1.todos import handlers

router = APIRouter(prefix="/todos", tags=["todos"])
router.include_router(handlers.router, prefix="", tags=["todos"])
