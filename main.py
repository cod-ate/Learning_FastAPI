from fastapi import FastAPI
from pydantic import BaseModel

app= FastAPI()

# Pydantic models

class User(BaseModel):
    name:str
    age:int
    email:str

@app.post("/createUser")
def create_user(user:User):
    return {
            "message":"User Created",
            "Data":user
            }