from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from app.application.services.carrera_service import CarreraService
from app.entrypoints.api.dependencies import get_carrera_service, get_current_user, get_current_admin
from app.entrypoints.api.schemas.carrera_schemas import CarreraCreate, CarreraUpdate, CarreraResponse
from app.domain.models.usuario import Usuario
from app.domain.exceptions.exceptions import (
    CarreraNoEncontrada,
    NombreCarreraYaExiste,
    OperacionNoPermitida
)

router = APIRouter(prefix="/carreras-academicas", tags=["Carreras Académicas"])

@router.post("/", response_model=CarreraResponse, status_code=status.HTTP_201_CREATED)
def crear_carrera(
    data: CarreraCreate,
    service: CarreraService = Depends(get_carrera_service),
    current_user: Usuario = Depends(get_current_admin)
):
    try:
        return service.crear_carrera(data, current_user)
    except NombreCarreraYaExiste as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=e.message)
    except OperacionNoPermitida as e:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=e.message)

@router.get("/", response_model=List[CarreraResponse])
def listar_carreras(
    service: CarreraService = Depends(get_carrera_service),
    current_user: Usuario = Depends(get_current_user)
):
    return service.listar_carreras()

@router.get("/{carrera_id}", response_model=CarreraResponse)
def obtener_carrera(
    carrera_id: int,
    service: CarreraService = Depends(get_carrera_service),
    current_user: Usuario = Depends(get_current_user)
):
    try:
        return service.obtener_por_id(carrera_id)
    except CarreraNoEncontrada as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=e.message)

@router.put("/{carrera_id}", response_model=CarreraResponse)
def actualizar_carrera(
    carrera_id: int,
    data: CarreraUpdate,
    service: CarreraService = Depends(get_carrera_service),
    current_user: Usuario = Depends(get_current_admin)
):
    try:
        return service.actualizar_carrera(carrera_id, data, current_user)
    except CarreraNoEncontrada as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=e.message)
    except NombreCarreraYaExiste as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=e.message)
    except OperacionNoPermitida as e:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=e.message)

@router.delete("/{carrera_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_carrera(
    carrera_id: int,
    service: CarreraService = Depends(get_carrera_service),
    current_user: Usuario = Depends(get_current_admin)
):
    try:
        service.eliminar_carrera(carrera_id, current_user)
    except CarreraNoEncontrada as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=e.message)
    except OperacionNoPermitida as e:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=e.message)