

from fastapi import FastAPI, HTTPException
from models import TodoCreate, Todo
import dbzero as db0

# Initialize dbzero and set the data directory and prefix (namespace)
# All data will be stored in the 'dbzero_data' folder under the 'todos' prefix
db0.init('dbzero_data', prefix='todos')

# Define a persistent Todo item using dbzero's @memo decorator
# This makes each TodoItem automatically saved and managed by dbzero
@db0.memo
class TodoItem:
    def __init__(self, title: str, completed: bool = False):
        self.title = title
        self.completed = completed

# Define a singleton root object to hold all todos
# Only one instance of TodoApp will exist (singleton=True)
@db0.memo(singleton=True)
class TodoApp:
    def __init__(self):
        # Use a list to store all TodoItem objects
        self.todos = []

# Get the singleton root object (will always return the same instance)
root = TodoApp()

# Create the FastAPI app
app = FastAPI()

# List all todos
# dbzero.uuid(todo) gets the unique, persistent ID for each TodoItem
@app.get("/todos", response_model=list[Todo])
def list_todos():
    return [Todo(id=db0.uuid(todo), title=todo.title, completed=todo.completed) for todo in root.todos]

# Create a new todo and add it to the root.todos list
@app.post("/todos", response_model=Todo)
def create_todo(todo: TodoCreate):
    t = TodoItem(title=todo.title, completed=todo.completed)
    root.todos.append(t)
    # dbzero.uuid(t) returns the unique ID for this todo
    return Todo(id=db0.uuid(t), title=t.title, completed=t.completed)

# Mark a todo as completed by its dbzero UUID
@app.put("/todos/{todo_id}", response_model=Todo)
def complete_todo(todo_id: str):
    for todo in root.todos:
        # Compare using dbzero.uuid(todo) for safe, persistent lookup
        if db0.uuid(todo) == todo_id:
            todo.completed = True
            return Todo(id=db0.uuid(todo), title=todo.title, completed=todo.completed)
    raise HTTPException(404, "Todo not found")

# Delete a todo by its dbzero UUID
@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: str):
    for i, todo in enumerate(root.todos):
        if db0.uuid(todo) == todo_id:
            del root.todos[i]
            return {"message": "Todo deleted"}
    raise HTTPException(404, "Todo not found")