from dataclasses import dataclass
from datetime import datetime
from typing import Optional
from enum import Enum

class NivelFormacion(str, Enum):
    TECNICO = "Técnico"
    TECNOLOGICO = "Tecnológico"
    PREGRADO = "Pregrado"
    ESPECIALIZACION = "Especialización"
    MAESTRIA = "Maestría"
    DOCTORADO = "Doctorado"

@dataclass
class CarreraAcademica:
    id: Optional[int]
    nombre: str
    numero_creditos: int
    numero_asignaturas: int
    numero_semestres: int
    nivel_formacion: NivelFormacion
    titulo: str
    valor_semestre: float
    universidad: str
    es_acreditada: bool
    perfiles: str
    area_conocimiento: str
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None