from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from app.application.services.usuario_service import UsuarioService
from app.entrypoints.api.dependencies import get_usuario_service, get_current_user, get_current_admin
from app.entrypoints.api.schemas.usuario_schemas import UsuarioResponse, UsuarioUpdate
from app.domain.models.usuario import Usuario
from app.domain.exceptions.exceptions import UsuarioNoEncontrado, OperacionNoPermitida

router = APIRouter(prefix="/usuarios", tags=["Usuarios"])

@router.get("/", response_model=List[UsuarioResponse])
def listar_usuarios(
    service: UsuarioService = Depends(get_usuario_service),
    current_user: Usuario = Depends(get_current_admin)
):
    return service.listar_usuarios()

@router.get("/me", response_model=UsuarioResponse)
def obtener_mi_perfil(current_user: Usuario = Depends(get_current_user)):
    return current_user

@router.get("/{usuario_id}", response_model=UsuarioResponse)
def obtener_usuario(
    usuario_id: int,
    service: UsuarioService = Depends(get_usuario_service),
    current_user: Usuario = Depends(get_current_user)
):
    try:
        return service.obtener_por_id(usuario_id)
    except UsuarioNoEncontrado as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=e.message)

@router.put("/{usuario_id}", response_model=UsuarioResponse)
def actualizar_usuario(
    usuario_id: int,
    data: UsuarioUpdate,
    service: UsuarioService = Depends(get_usuario_service),
    current_user: Usuario = Depends(get_current_user)
):
    try:
        return service.actualizar_usuario(usuario_id, data, current_user)
    except UsuarioNoEncontrado as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=e.message)
    except OperacionNoPermitida as e:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=e.message)

@router.delete("/{usuario_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_usuario(
    usuario_id: int,
    service: UsuarioService = Depends(get_usuario_service),
    current_user: Usuario = Depends(get_current_admin)
):
    try:
        service.eliminar_usuario(usuario_id, current_user)
    except UsuarioNoEncontrado as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=e.message)
    except OperacionNoPermitida as e:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=e.message)