# main.py
from fastapi import FastAPI, HTTPException, Body
from pydantic import BaseModel
from typing import List, Optional
import uvicorn

app = FastAPI(
    title="Simple Todo API",
    description="A comprehensive FastAPI example for learning Docker. This API manages a simple in-memory todo list with CRUD operations.",
    version="1.0.0"
)

# In-memory database (list of dicts)
todos = []
next_id = 1

class TodoItem(BaseModel):
    id: Optional[int] = None
    title: str
    description: Optional[str] = None
    completed: bool = False

@app.get("/", summary="Welcome endpoint")
def read_root():
    return {"message": "Welcome to the Todo API! Visit /docs for Swagger UI or /redoc for ReDoc."}

@app.get("/todos", response_model=List[TodoItem], summary="Get all todos")
def get_todos():
    return todos

@app.post("/todos", response_model=TodoItem, summary="Create a new todo")
def create_todo(item: TodoItem = Body(...)):
    global next_id
    item.id = next_id
    next_id += 1
    todos.append(item)
    return item

@app.get("/todos/{todo_id}", response_model=TodoItem, summary="Get a specific todo by ID")
def get_todo(todo_id: int):
    for todo in todos:
        if todo.id == todo_id:
            return todo
    raise HTTPException(status_code=404, detail="Todo not found")

@app.put("/todos/{todo_id}", response_model=TodoItem, summary="Update a todo by ID")
def update_todo(todo_id: int, updated_item: TodoItem = Body(...)):
    for i, todo in enumerate(todos):
        if todo.id == todo_id:
            updated_item.id = todo_id  # Preserve ID
            todos[i] = updated_item
            return updated_item
    raise HTTPException(status_code=404, detail="Todo not found")

@app.delete("/todos/{todo_id}", summary="Delete a todo by ID")
def delete_todo(todo_id: int):
    for i, todo in enumerate(todos):
        if todo.id == todo_id:
            del todos[i]
            return {"message": "Todo deleted successfully"}
    raise HTTPException(status_code=404, detail="Todo not found")

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
