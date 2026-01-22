from typing import List, Optional
from sqlmodel import Session, select
from slice_architecture.models import Todo

def get_todo(session: Session, todo_id: int) -> Optional[Todo]:
    return session.get(Todo, todo_id)

def list_todos(session: Session) -> List[Todo]:
    return session.exec(select(Todo).order_by(Todo.id)).all()

def create_todo(session: Session, todo: Todo) -> Todo:
    session.add(todo)
    session.commit()
    session.refresh(todo)
    return todo

def update_todo(session: Session, db_todo: Todo, data: dict) -> Todo:
    for key, value in data.items():
        setattr(db_todo, key, value)
    session.add(db_todo)
    session.commit()
    session.refresh(db_todo)
    return db_todo

def delete_todo(session: Session, db_todo: Todo) -> None:
    session.delete(db_todo)
    session.commit()
