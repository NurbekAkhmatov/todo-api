from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import todos, auth
from app.config import settings

app = FastAPI(title="Todo API", description="Todo API with FastAPI", version="1.0.0")

# CORS sozlamalari
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:8000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(todos.router)
app.include_router(auth.router)  # <-- YANGI QO'SHILDI

@app.get("/")
def root():
    return {"message": "Todo API ishlayapti!"}

@app.get("/settings")
def get_settings():
    return {
        "debug": settings.DEBUG,
        "algorithm": settings.ALGORITHM,
        "token_expire_minutes": settings.ACCESS_TOKEN_EXPIRE_MINUTES
    }