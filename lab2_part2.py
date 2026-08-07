# Name: Diego Paul Lee Tian
# Section: CS 315

from fastapi import FastAPI, Path, Query

app = FastAPI()

# Global Databases for Part II
tasks_db: list[str] = ["Setup environment", "Write unit tests", "Deploy application"]

inventory_db: dict[int, str] = {
    501: "Mechanical Keyboard",
    502: "Ergonomic Mouse",
    503: "USB-C Hub"
}


# Problem 3: In-Memory List CRUD (Task Queue)
@app.get("/tasks")
def get_tasks():
    return {
        "tasks": tasks_db,
        "total": len(tasks_db)
    }

@app.post("/tasks")
def create_task(
    task_name: str = Query(..., min_length=3, max_length=50)
):
    tasks_db.append(task_name)
    return {
        "message": "Task added successfully",
        "tasks": tasks_db
    }

@app.delete("/tasks/{task_index}")
def delete_task(
    task_index: int = Path(..., ge=0)
):
    if task_index < len(tasks_db):
        deleted_task = tasks_db.pop(task_index)
        return {
            "message": "Task removed",
            "deleted": deleted_task
        }
    return {"error": "Index out of range"}


# Problem 4: In-Memory Dictionary CRUD (Store Inventory)
@app.get("/inventory")
def get_inventory():
    return inventory_db

@app.get("/inventory/{item_id}")
def get_inventory_item(
    item_id: int = Path(..., gt=0)
):
    if item_id in inventory_db:
        return {
            "item_id": item_id,
            "item_name": inventory_db[item_id]
        }
    return {"error": "Item not found"}

@app.post("/inventory/{item_id}")
def create_inventory_item(
    item_id: int = Path(..., gt=0),
    item_name: str = Query(..., min_length=2, max_length=30)
):
    inventory_db[item_id] = item_name
    return {
        "message": "Item added/updated successfully",
        "item_id": item_id,
        "item_name": item_name
    }

@app.delete("/inventory/{item_id}")
def delete_inventory_item(
    item_id: int = Path(..., gt=0)
):
    if item_id in inventory_db:
        deleted_name = inventory_db.pop(item_id)
        return {
            "message": "Item deleted successfully",
            "deleted_item_id": item_id,
            "deleted_item_name": deleted_name
        }
    return {"error": "Item not found"}
