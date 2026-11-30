from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime
from app.domain.models.carrera_academica import NivelFormacion

class CarreraCreate(BaseModel):
    nombre: str = Field(..., min_length=3, max_length=150)
    numero_creditos: int = Field(..., gt=0)
    numero_asignaturas: int = Field(..., gt=0)
    numero_semestres: int = Field(..., gt=0)
    nivel_formacion: NivelFormacion
    titulo: str = Field(..., min_length=3, max_length=150)
    valor_semestre: float = Field(..., gt=0)
    universidad: str = Field(..., min_length=3, max_length=150)
    es_acreditada: bool = False
    perfiles: Optional[str] = None
    area_conocimiento: str = Field(..., min_length=3, max_length=100)

class CarreraUpdate(BaseModel):
    nombre: Optional[str] = Field(None, min_length=3, max_length=150)
    numero_creditos: Optional[int] = Field(None, gt=0)
    numero_asignaturas: Optional[int] = Field(None, gt=0)
    numero_semestres: Optional[int] = Field(None, gt=0)
    nivel_formacion: Optional[NivelFormacion] = None
    titulo: Optional[str] = Field(None, min_length=3, max_length=150)
    valor_semestre: Optional[float] = Field(None, gt=0)
    universidad: Optional[str] = Field(None, min_length=3, max_length=150)
    es_acreditada: Optional[bool] = None
    perfiles: Optional[str] = None
    area_conocimiento: Optional[str] = Field(None, min_length=3, max_length=100)

class CarreraResponse(BaseModel):
    id: int
    nombre: str
    numero_creditos: int
    numero_asignaturas: int
    numero_semestres: int
    nivel_formacion: NivelFormacion
    titulo: str
    valor_semestre: float
    universidad: str
    es_acreditada: bool
    perfiles: Optional[str] = None
    area_conocimiento: str
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True