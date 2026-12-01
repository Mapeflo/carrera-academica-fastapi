from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.entrypoints.api.routers.auth import router as auth_router
from app.entrypoints.api.routers.usuario_router import router as usuario_router
from app.entrypoints.api.routers.carrera_router import router as carrera_router

app = FastAPI(
    title="Carrera Académica API",
    description="API desarrollada con FastAPI + Arquitectura Hexagonal",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router, prefix="/api")
app.include_router(usuario_router, prefix="/api")
app.include_router(carrera_router, prefix="/api")

@app.get("/")
def root():
    return {
        "message": "API de Carrera Académica funcionando correctamente",
        "docs": "/docs"
    }

@app.get("/health")
def health():
    return {"status": "UP"}