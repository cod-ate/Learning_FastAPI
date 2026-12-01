from fastapi import FastAPI,status,HTTPException

app= FastAPI()
# setting custom status codes
@app.post("/createUser", status_code= status.HTTP_201_CREATED)
def set_user():
    return {
        "Message":"User created"
    }

# setting custom status codes
@app.get("/getUser", status_code=status.HTTP_200_OK)
def get_users():
    return{
        "Status": "Successfull",
        "Data": {
            "Name":"Utsav",
            "Age":22
        }
    }

# raising custom errors using HTTPException
@app.get("/users/{user_id}")
def get_user(user_id:int):
    if user_id != 1:
        raise HTTPException(
            status_code= 404, # manually setting status code
            detail="User not found"
        )
    return{
        "id":1,
        "name":"utsav"
    }
