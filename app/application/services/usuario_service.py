from typing import List
from app.application.ports.usuario_repository import UsuarioRepositoryPort
from app.domain.models.usuario import Usuario, Rol
from app.domain.exceptions.exceptions import (
    UsuarioNoEncontrado,
    EmailYaRegistrado,
    CredencialesInvalidas,
    OperacionNoPermitida
)
from app.infrastructure.security.security import hash_password, verify_password, create_access_token
from app.entrypoints.api.schemas.usuario_schemas import UsuarioCreate, UsuarioUpdate

class UsuarioService:

    def __init__(self, usuario_repo: UsuarioRepositoryPort):
        self.usuario_repo = usuario_repo

    def registrar_usuario(self, data: UsuarioCreate) -> Usuario:
        # Verificar si el email ya existe
        if self.usuario_repo.find_by_email(data.email):
            raise EmailYaRegistrado(data.email)

        usuario = Usuario(
            id=None,
            nombre=data.nombre,
            email=data.email,
            password=hash_password(data.password),
            rol=data.rol,
            activo=True
        )
        return self.usuario_repo.save(usuario)

    def login(self, email: str, password: str) -> str:
        usuario = self.usuario_repo.find_by_email(email)
        if not usuario or not verify_password(password, usuario.password):
            raise CredencialesInvalidas()

        if not usuario.activo:
            raise OperacionNoPermitida("El usuario está inactivo")

        token_data = {
            "sub": str(usuario.id),
            "email": usuario.email,
            "rol": usuario.rol.value
        }
        return create_access_token(token_data)

    def obtener_por_id(self, id: int) -> Usuario:
        usuario = self.usuario_repo.find_by_id(id)
        if not usuario:
            raise UsuarioNoEncontrado(id)
        return usuario

    def listar_usuarios(self) -> List[Usuario]:
        return self.usuario_repo.find_all()

    def actualizar_usuario(self, id: int, data: UsuarioUpdate, current_user: Usuario) -> Usuario:
        usuario = self.obtener_por_id(id)

        # Solo admin puede cambiar roles o actualizar otros usuarios
        if current_user.rol != Rol.ADMIN and current_user.id != id:
            raise OperacionNoPermitida()

        if data.nombre is not None:
            usuario.nombre = data.nombre
        if data.email is not None:
            usuario.email = data.email
        if data.password is not None:
            usuario.password = hash_password(data.password)
        if data.rol is not None and current_user.rol == Rol.ADMIN:
            usuario.rol = data.rol
        if data.activo is not None and current_user.rol == Rol.ADMIN:
            usuario.activo = data.activo

        return self.usuario_repo.update(usuario)

    def eliminar_usuario(self, id: int, current_user: Usuario) -> None:
        if current_user.rol != Rol.ADMIN:
            raise OperacionNoPermitida("Solo un administrador puede eliminar usuarios")

        usuario = self.obtener_por_id(id)
        self.usuario_repo.delete(usuario.id)