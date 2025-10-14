from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# importa routers DESPUÉS de crear la instancia (o justo antes de incluirlos),
# pero la instancia `app` debe existir ya.
app = FastAPI(title="BookMySeat API")

# CORS (ajusta orígenes si quieres)
origins = ["http://web.localhost", "http://localhost:3000", "http://127.0.0.1:3000"]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# health
@app.get("/health")
def health():
    return {"ok": True}

# importa y registra routers
from app.routers import events, auth  # noqa: E402

app.include_router(auth.router)    # si auth tiene prefix="/auth", lo respeta
app.include_router(events.router)  # deja /events como lo venías usando