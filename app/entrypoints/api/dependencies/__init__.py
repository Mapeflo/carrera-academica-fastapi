from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session

from app.infrastructure.database.database import get_db
from app.infrastructure.repositories.usuario_repository import UsuarioRepository
from app.infrastructure.repositories.carrera_repository import CarreraRepository
from app.application.services.usuario_service import UsuarioService
from app.application.services.carrera_service import CarreraService
from app.infrastructure.security.security import decode_access_token
from app.domain.models.usuario import Usuario, Rol
from app.domain.exceptions.exceptions import UsuarioNoEncontrado

security = HTTPBearer()

def get_usuario_repository(db: Session = Depends(get_db)) -> UsuarioRepository:
    return UsuarioRepository(db)

def get_carrera_repository(db: Session = Depends(get_db)) -> CarreraRepository:
    return CarreraRepository(db)

def get_usuario_service(repo: UsuarioRepository = Depends(get_usuario_repository)) -> UsuarioService:
    return UsuarioService(repo)

def get_carrera_service(repo: CarreraRepository = Depends(get_carrera_repository)) -> CarreraService:
    return CarreraService(repo)

def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    usuario_service: UsuarioService = Depends(get_usuario_service)
) -> Usuario:
    token = credentials.credentials
    payload = decode_access_token(token)
    
    if payload is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token inválido o expirado",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    user_id = payload.get("sub")
    if user_id is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Token inválido")
    
    try:
        user = usuario_service.obtener_por_id(int(user_id))
        if not user.activo:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Usuario inactivo")
        return user
    except UsuarioNoEncontrado:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Usuario no encontrado")

def get_current_admin(current_user: Usuario = Depends(get_current_user)) -> Usuario:
    if current_user.rol != Rol.ADMIN:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Se requieren permisos de administrador"
        )
    return current_user