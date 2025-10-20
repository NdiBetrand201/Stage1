from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Hello from AWS Deployment with FastAPI! by @Pepsin /Ndi Betrand"}