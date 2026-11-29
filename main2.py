from fastapi import FastAPI
from pydantic import BaseModel

app= FastAPI()
users= []

class User(BaseModel):
    name:str; age:int; password:str

# this class saves from revealing credentials to client side condition is 
# variable name must be same as main class
class UserResponse(BaseModel):
    name:str; age:int

@app.post("/users")
def set_user(user:User):
    users.append(user)
    return {"Message":"User added"}

@app.get("/users", response_model=list[UserResponse])
def get_user():
    return users


# request model: client sends the data to the backend
# response model: backend sends the data to the client
