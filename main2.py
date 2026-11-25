from fastapi import FastAPI
from pydantic import BaseModel

app= FastAPI()

# Nested-Model

class Address(BaseModel):
    city:str
    pincode:int

class User(BaseModel):
    name:str
    age:int
    address:Address

@app.post("/createUser")
def create_user(user:User):
    return user