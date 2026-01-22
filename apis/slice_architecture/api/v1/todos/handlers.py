from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from sqlmodel import Session
from slice_architecture.core import get_session
from slice_architecture.api.v1.todos import schemas
from slice_architecture.api.v1.todos import service as todo_service

router = APIRouter()

@router.post("/", response_model=schemas.TodoRead, status_code=status.HTTP_201_CREATED)
def create_todo(payload: schemas.TodoCreate, session: Session = Depends(get_session)):
    todo = todo_service.create_todo(session, payload.title, payload.description)
    return todo

@router.get("/", response_model=List[schemas.TodoRead])
def list_todos(session: Session = Depends(get_session)):
    return todo_service.list_todos(session)

@router.get("/{todo_id}", response_model=schemas.TodoRead)
def get_todo(todo_id: int, session: Session = Depends(get_session)):
    todo = todo_service.get_todo(session, todo_id)
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    return todo

@router.put("/{todo_id}", response_model=schemas.TodoRead)
def update_todo(todo_id: int, payload: schemas.TodoUpdate, session: Session = Depends(get_session)):
    db_todo = todo_service.get_todo(session, todo_id)
    if not db_todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    data = payload.dict(exclude_unset=True)
    updated = todo_service.update_todo(session, db_todo, data)
    return updated

@router.delete("/{todo_id}")
def delete_todo(todo_id: int, session: Session = Depends(get_session)):
    db_todo = todo_service.get_todo(session, todo_id)
    if not db_todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    todo_service.delete_todo(session, db_todo)
    return {"message": "Todo deleted"}
