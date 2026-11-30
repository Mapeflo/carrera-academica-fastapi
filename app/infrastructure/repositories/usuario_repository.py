from typing import List, Optional
from sqlalchemy.orm import Session
from app.application.ports.usuario_repository import UsuarioRepositoryPort
from app.domain.models.usuario import Usuario, Rol
from app.infrastructure.database.models import UsuarioORM

class UsuarioRepository(UsuarioRepositoryPort):

    def __init__(self, db: Session):
        self.db = db

    def _to_domain(self, usuario_orm: UsuarioORM) -> Usuario:
        return Usuario(
            id=usuario_orm.id,
            nombre=usuario_orm.nombre,
            email=usuario_orm.email,
            password=usuario_orm.password,
            rol=Rol(usuario_orm.rol.value),
            activo=usuario_orm.activo,
            created_at=usuario_orm.created_at,
            updated_at=usuario_orm.updated_at
        )

    def _to_orm(self, usuario: Usuario) -> UsuarioORM:
        return UsuarioORM(
            id=usuario.id,
            nombre=usuario.nombre,
            email=usuario.email,
            password=usuario.password,
            rol=usuario.rol.value,
            activo=usuario.activo
        )

    def save(self, usuario: Usuario) -> Usuario:
        usuario_orm = self._to_orm(usuario)
        self.db.add(usuario_orm)
        self.db.commit()
        self.db.refresh(usuario_orm)
        return self._to_domain(usuario_orm)

    def find_by_id(self, id: int) -> Optional[Usuario]:
        usuario_orm = self.db.query(UsuarioORM).filter(UsuarioORM.id == id).first()
        if not usuario_orm:
            return None
        return self._to_domain(usuario_orm)

    def find_by_email(self, email: str) -> Optional[Usuario]:
        usuario_orm = self.db.query(UsuarioORM).filter(UsuarioORM.email == email).first()
        if not usuario_orm:
            return None
        return self._to_domain(usuario_orm)

    def find_all(self) -> List[Usuario]:
        usuarios_orm = self.db.query(UsuarioORM).all()
        return [self._to_domain(u) for u in usuarios_orm]

    def update(self, usuario: Usuario) -> Usuario:
        usuario_orm = self.db.query(UsuarioORM).filter(UsuarioORM.id == usuario.id).first()
        if not usuario_orm:
            return None

        usuario_orm.nombre = usuario.nombre
        usuario_orm.email = usuario.email
        usuario_orm.password = usuario.password
        usuario_orm.rol = usuario.rol.value
        usuario_orm.activo = usuario.activo

        self.db.commit()
        self.db.refresh(usuario_orm)
        return self._to_domain(usuario_orm)

    def delete(self, id: int) -> None:
        usuario_orm = self.db.query(UsuarioORM).filter(UsuarioORM.id == id).first()
        if usuario_orm:
            self.db.delete(usuario_orm)
            self.db.commit()