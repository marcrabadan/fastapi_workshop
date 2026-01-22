from fastapi import FastAPI
from sqlmodel import SQLModel
from slice_architecture.core import engine
from slice_architecture.api.v1.todos import routes as todos_routes
from slice_architecture.api.v2.todos import routes as todos_v2_routes

app = FastAPI(
    title="Slice Architecture TODOs",
    description="Vertical-slice FastAPI & API versioning",
    version="1.0.0",
)

app.include_router(todos_routes.router, prefix="/api/v1")
app.include_router(todos_v2_routes.router, prefix="/api/v2")

@app.on_event("startup")
def on_startup():
    SQLModel.metadata.create_all(engine)

@app.get("/")
def root():
    return {"message": "Slice Architecture TODOs. See /docs for API docs."}
