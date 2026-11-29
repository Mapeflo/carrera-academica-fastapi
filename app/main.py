from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="Carrera Académica API",
    description="API desarrollada con FastAPI + Arquitectura Hexagonal",
    version="1.0.0"
)

# Permitir peticiones desde cualquier origen (útil para Postman y el frontend)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {
        "message": "API de Carrera Académica funcionando correctamente",
        "docs": "/docs"
    }

@app.get("/health")
def health():
    return {"status": "UP"}