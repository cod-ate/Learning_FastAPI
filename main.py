from fastapi import FastAPI,Request

app=FastAPI()

@app.middleware("http")
async def my_middleware(req:Request, call_next):
    print('Request received')

    response= await call_next(req)
    print('response sent')
    return response