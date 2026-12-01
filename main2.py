from fastapi import FastAPI
from fastapi.responses import JSONResponse

app= FastAPI()

# custom exception
class UserNotFoundException(Exception):
    def __init__(self,name:str):
        self.name= name

# global exception handler
@app.exception_handler(UserNotFoundException)
def user_not_found_exception(exc:UserNotFoundException):
    return JSONResponse(
        status_code= 404,
        content={
            "status":"Error",
            "message":f"User {exc.name} not found"
        })

@app.get("/users/{user_id}")
def get_user(name:str):
    if name != "utsav":
        raise UserNotFoundException(name)
    return {"Name":name}