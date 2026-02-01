from pydantic import BaseModel

class TodoCreate(BaseModel):
    title: str
    completed: bool = False

class Todo(BaseModel):
    id: str
    title: str
    completed: bool