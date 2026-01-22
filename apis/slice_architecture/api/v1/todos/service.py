from sqlmodel import Session
from slice_architecture.api.v1.todos import repository as repo
from slice_architecture.models import Todo

def create_todo(session: Session, title: str, description: str | None) -> Todo:
    todo = Todo(title=title, description=description)
    return repo.create_todo(session, todo)

def list_todos(session: Session):
    return repo.list_todos(session)

def get_todo(session: Session, todo_id: int):
    return repo.get_todo(session, todo_id)

def update_todo(session: Session, db_todo: Todo, data: dict):
    return repo.update_todo(session, db_todo, data)

def delete_todo(session: Session, db_todo: Todo):
    return repo.delete_todo(session, db_todo)
