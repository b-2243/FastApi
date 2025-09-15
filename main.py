from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

class chain(BaseModel):
    id: int
    name: str
    origin: str

app = FastAPI()

teas : List[chain] = []

@app.get("/")
def home_page():
    return {"message": "Welcome to the Tea API!"}

@app.get("/teas")
def get_teas():
    return teas


@app.post("/add_teas")
def add_tea(tea:chain):
    teas.append(tea)
    return tea


@app.put("/teas/{tea_id}")
def update_tea(tea_id: int, updated_tea: chain):
    for index,tea in enumerate(teas):
        if tea.id == tea_id:
            teas[index] = updated_tea
            return updated_tea
        
@app.delete("/teas/{tea_id}")
def delete_tea(tea_id: int):
    for index, tea in enumerate(teas):
        if tea.id == tea_id:
            deleted_tea = teas.pop(index)
            return deleted_tea        