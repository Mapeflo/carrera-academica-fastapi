from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime, Enum, Text
from sqlalchemy.sql import func
from app.infrastructure.database.database import Base
import enum

class RolEnum(str, enum.Enum):
    admin = "admin"
    user = "user"

class NivelFormacionEnum(str, enum.Enum):
    TECNICO = "Técnico"
    TECNOLOGICO = "Tecnológico"
    PREGRADO = "Pregrado"
    ESPECIALIZACION = "Especialización"
    MAESTRIA = "Maestría"
    DOCTORADO = "Doctorado"

class UsuarioORM(Base):
    __tablename__ = "usuarios"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    nombre = Column(String(100), nullable=False)
    email = Column(String(150), unique=True, nullable=False, index=True)
    password = Column(String(255), nullable=False)
    rol = Column(Enum(RolEnum), default=RolEnum.user, nullable=False)
    activo = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

class CarreraAcademicaORM(Base):
    __tablename__ = "carreras_academicas"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    nombre = Column(String(150), unique=True, nullable=False)
    numero_creditos = Column(Integer, nullable=False)
    numero_asignaturas = Column(Integer, nullable=False)
    numero_semestres = Column(Integer, nullable=False)
    nivel_formacion = Column(Enum(NivelFormacionEnum), nullable=False)
    titulo = Column(String(150), nullable=False)
    valor_semestre = Column(Float, nullable=False)
    universidad = Column(String(150), nullable=False)
    es_acreditada = Column(Boolean, default=False)
    perfiles = Column(Text, nullable=True)
    area_conocimiento = Column(String(100), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())