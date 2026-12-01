from fastapi import APIRouter, Depends, HTTPException, status
from app.application.services.usuario_service import UsuarioService
from app.entrypoints.api.dependencies import get_usuario_service
from app.entrypoints.api.schemas.usuario_schemas import LoginRequest, TokenResponse, UsuarioCreate, UsuarioResponse
from app.domain.exceptions.exceptions import CredencialesInvalidas, EmailYaRegistrado, OperacionNoPermitida

router = APIRouter(prefix="/auth", tags=["Autenticación"])

@router.post("/register", response_model=UsuarioResponse, status_code=status.HTTP_201_CREATED)
def register(data: UsuarioCreate, service: UsuarioService = Depends(get_usuario_service)):
    try:
        usuario = service.registrar_usuario(data)
        return usuario
    except EmailYaRegistrado as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=e.message)

@router.post("/login", response_model=TokenResponse)
def login(data: LoginRequest, service: UsuarioService = Depends(get_usuario_service)):
    try:
        token = service.login(data.email, data.password)
        return {"access_token": token, "token_type": "bearer"}
    except (CredencialesInvalidas, OperacionNoPermitida) as e:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail=e.message)