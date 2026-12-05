from fastapi import FastAPI,Header,HTTPException,Depends

app= FastAPI()


# simple authorization example..
def verify_token(token:str = Header(None)):
    if token != 'mysecrettoken':
        raise HTTPException(
            status_code= 401,
            detail= "Unauthorized"
        )
    return {
        'user':'authorized user'
    }

@app.get('/secure-data')
def secure_data(user= Depends(verify_token)):
    return {
        'message':'secure data accessed',
        'user':user
    }