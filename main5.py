from fastapi import FastAPI, Request
import time

app= FastAPI()

@app.middleware("http")
async def log_middleware(req:Request, call_next):
    start_time= time.time()
    resp= await call_next(req)
    process_time= time.time()-start_time
    print(f"Path: {req.url.path} | Time: {process_time}")
    print('hoi')
    
    return resp

# middleware is used for testing, debugging, rate limiting, authentication, request validation, logging, etc
# middleware is for global use and dependency is used for particular route