from fastapi import FastAPI
from pydantic import BaseModel

# Path + Query + Body Combo

app= FastAPI()

users= []

class User(BaseModel):
    name: str
    age: int

@app.post("/users")
def set_user(user:User):
    users.append(user)
    return {
        "Message":"User created",
        "Data": user
    }


# different way to perform update
@app.put("/users")
def update_user(user_id:int, user:User, notify:bool=False):
    if user_id < len(users):
        users[user_id]= user
        return {
            "Message":"User updated",
            "Notify":notify,
            "Data":user
        }
    return {"Error":"User not found"}