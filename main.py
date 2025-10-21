from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

app = FastAPI(title="Kitchen Service")

class Meal(BaseModel):
    id: int
    order_id: int
    dish_name: str
    status: str

meals: List[Meal] = []

@app.get("/meals", response_model=List[Meal])
def get_meals():
    return meals

@app.post("/meals", response_model=Meal)
def create_meal(meal: Meal):
    meals.append(meal)
    return meal

@app.get("/meals/{meal_id}", response_model=Meal)
def get_meal(meal_id: int):
    for m in meals:
        if m.id == meal_id:
            return m
    raise HTTPException(status_code=404, detail="Meal not found")
