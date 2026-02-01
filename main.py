from fastapi import FastAPI, HTTPException, APIRouter
from models import TodoCreate, Todo
import dbzero as db0
from fastapi.openapi.docs import get_swagger_ui_html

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
            
    def __load__(self):
        """
        The __load__ method is called by db0.load to serialize the object for API responses
        """
        return {
            # dbzero.uuid(t) returns the unique ID for this todo
            "uuid": db0.uuid(self),
            # load_all loads all attributes of this object
            **db0.load_all(self)
        }
    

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

# Enable Swagger UI
router = APIRouter()
app.include_router(router, prefix="/api")

# List all todos
# dbzero.uuid(todo) gets the unique, persistent ID for each TodoItem
@app.get("/todos", response_model=list[Todo])
def list_todos():
    return [db0.load(todo) for todo in root.todos]

# Create a new todo and add it to the root.todos list
@app.post("/todos", response_model=Todo)
def create_todo(todo: TodoCreate):
    t = TodoItem(title=todo.title, completed=todo.completed)
    root.todos.append(t)
    return db0.load(t)

# Mark a todo as completed by its dbzero UUID
@app.put("/todos/{todo_id}", response_model=Todo)
def complete_todo(todo_id: str):
    # Use db0.fetch to get the TodoItem by its UUID (type-safe)
    try:
        t = db0.fetch(TodoItem, todo_id)
        t.completed = True
        return db0.load(t)
    except:
        raise HTTPException(404, "Todo not found")

# Delete a todo by its dbzero UUID
@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: str):
    t = db0.fetch(TodoItem, todo_id)
    # NOTE: this is just for demonstration purposes
    # Scan is not the most efficient approach, for better performance
    # consider using either: dbzero tags, db0.index, dict or set
    for i, todo in enumerate(root.todos):
        if todo == t:            
            root.todos.pop(i)
            return {"message": "Todo deleted"}
    raise HTTPException(404, "Todo not found")

@app.get("/docs", include_in_schema=False)
async def swagger_ui():
    return get_swagger_ui_html(openapi_url=app.openapi_url, title="Swagger UI")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)