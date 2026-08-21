from fastapi import FastAPI
from backend.api.routes import router

app = FastAPI(title="AI Financial Intelligence Platform")

app.include_router(router)


@app.get("/")
def home():
    return {"status": "AI Finance Platform Running"}