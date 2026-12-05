from fastapi import FastAPI, Depends

app= FastAPI()

# Dependency injection (used to avoid redudancy; making the code reusable)
def common_logic():
    return{
        "user":"Guest"
    }
 

@app.get("/home")
def my_home(data= Depends(common_logic)):
    return data

@app.get("/profile")
def my_profile(data= Depends(common_logic)): 
    return data

@app.get("/dashboard")
def my_dashboard(data= Depends(common_logic)):
    return data



# in case where function has parameters then the function accepts input from url 
# in the form of query parameter; ex:(/profile?username=Utsav) or else default is 'Guest'
# def common_logic(username: str='Guest'):
#     return{
#         "user":username,
#         'status':'active'
#     }

