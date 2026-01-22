from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from sqlmodel import Session
from slice_architecture.core import get_session
from slice_architecture.api.v2.todos import schemas
from slice_architecture.api.v1.todos import service as v1_service
from slice_architecture.models import Todo

router = APIRouter()

@router.post("/", response_model=schemas.TodoReadV2, status_code=status.HTTP_201_CREATED)
def create_todo(payload: schemas.TodoCreateV2, session: Session = Depends(get_session)):
    todo = Todo(
        title=payload.title,
        description=payload.description,
        priority=payload.priority,
        due_date=payload.due_date,
    )
    created = v1_service.create_todo(session, todo.title, todo.description)
    
    if payload.priority is not None or payload.due_date is not None:
        data = {}
        if payload.priority is not None:
            data["priority"] = payload.priority
        if payload.due_date is not None:
            data["due_date"] = payload.due_date
        created = v1_service.update_todo(session, created, data)
    return created

@router.get("/", response_model=List[schemas.TodoReadV2])
def list_todos(session: Session = Depends(get_session)):
    return v1_service.list_todos(session)

@router.get("/{todo_id}", response_model=schemas.TodoReadV2)
def get_todo(todo_id: int, session: Session = Depends(get_session)):
    todo = v1_service.get_todo(session, todo_id)
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    return todo

@router.put("/{todo_id}", response_model=schemas.TodoReadV2)
def update_todo(todo_id: int, payload: schemas.TodoUpdateV2, session: Session = Depends(get_session)):
    db_todo = v1_service.get_todo(session, todo_id)
    if not db_todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    data = payload.model_dump(exclude_unset=True)
    updated = v1_service.update_todo(session, db_todo, data)
    return updated

@router.delete("/{todo_id}")
def delete_todo(todo_id: int, session: Session = Depends(get_session)):
    db_todo = v1_service.get_todo(session, todo_id)
    if not db_todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    v1_service.delete_todo(session, db_todo)
    return {"message": "Todo deleted"}
