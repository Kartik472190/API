from fastapi import  FastAPI,HTTPException,Query
from typing import Annotated
import random
app = FastAPI(title="API")
items_db = []

@app.get("/")
def home():
    return{"message":"Hello API"}

@app.get("/about")
def about():
    return{ "application": "Task Management API",
    "version": "1.0"}

@app.get("/health")
def health():
    return{ "status": "running"}

@app.get("/users/{user_id}")
def get_userid(user_id:int):
    return{"user_id":user_id,"status":"user found"}

@app.get("/product/")
def get_product(category:str = "all"):
    return{"category_filter":category}

from pydantic import BaseModel, Field
class Student(BaseModel):
    name: str = Field(min_lenght=1, max_lenght=100)
    age: int = Field(g=1,le=120)
    is_active: bool = True

@app.post("/students")
def student_id(student: Student):
    return student

class TaskInput(BaseModel):
    title: str = Field(min_length=1,max_length=100)
    done:bool = False

class Task(BaseModel):
    id: int
    title: str
    done: bool
    user_id: int

tasks = {}
next_id = 1


@app.post("/tasks", status_code=201) 
def create_task(task:TaskInput):
    global next_id

    new_task = Task(
        id = next_id,
        title = task.title,
        done = task.done,
        user_id = 1   
    )   

    tasks[next_id] = new_task.model_dump()
    next_id += 1


    return new_task



@app.get("/tasks")
def get_tasks():
    return tasks


@app.get("/radom/{max_value}")
async def _random_numbers(max_value: int):
    return{"max": max_value,
           "random_number": random.randint(1,max_value)
           }

    if max_value < 1:
        raise HTTPException(
            status_code=422,
            detail="Input should be a valid integer, unable to parse string as an integer"
        )


@app.get("/random-between")
def get_random_between(
    min_val:Annotated[int,Query(
        title="minimum no.",
        description="The minimum no. is:",
        ge=1,
        le=1000
    )]=1,

    max_val: Annotated[int,Query(
        title="maximum no.",
        description="The maximum no. is:",
        ge=1,
        le=1000
    )]=1,
):
    if min_val > max_val:
        raise HTTPException(
        status_code=400,
        detail="Min Value cann't be greater"
           )
    return{
        "min":min_val,
        "max":max_val 
    }


@app.post("/items")
def add_item(body:dict):
    items_name = body.get("name")

    if items_name in items_db:
        raise HTTPException(status_code=400, detail="Already in list")

    if   not items_name:
        raise HTTPException(status_code=400, detail="'name' is required")

    items_db.append(items_name)
    return{
        "message":"item added succesfully","New item":items_name
    }


    
@app.get("/items")
def get_randomized_items():
    randomized = items_db.copy()
    random.shuffle(randomized)
    return {
        "original_order": items_db,
        "randomized_order": randomized,
        "count": len(items_db)
    }

@app.put("/item/{udate_item}")
def update_item(update_item_name:str, body:dict):

    if update_item not in items_db:
        raise HTTPException(status_code=400, detail="Not found")

    return{
        "Item udate sucefully":update_item

    }


tags_metadata = [
    {
        "name": "Random Playground",
        "description": "Generate random numbers",
    },
    {
        "name": "Random Items Management",
        "description": "Create, shuffle, read, update and delete items",
    },
]

ram = FastAPI( 
    title="Randomizer API",
    description="Shuffle lists, pick random items, and generate random numbers.",
    version="1.0.0",
    openapi_tags=tags_metadata,
)


import random

@ram.get("/random-number", tags=["Random Playground"])
async def get_random_number():
    return {"number": random.randint(1, 100)}
    

