from fastapi import FastAPI, Depends, HTTPException
from app.routers import events
from app.routers import auth, tickets
from app.deps import get_current_user

app = FastAPI(title="BookMySeat", version="0.0.1")

@app.get("/health")
def health():
    return {"ok": True}

# Rutas públicas
app.include_router(events.router)
app.include_router(auth.router)

# Rutas que requieren auth
app.include_router(tickets.router)
