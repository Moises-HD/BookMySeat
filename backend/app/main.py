from fastapi import FastAPI
from app.routers import events

app = FastAPI(title="BookMySeat", version="0.0.1")

@app.get("/health")
def health():
    return {"ok": True}

app.include_router(events.router)