from typing import List, Optional
from sqlalchemy.orm import Session
from app.application.ports.carrera_repository import CarreraRepositoryPort
from app.domain.models.carrera_academica import CarreraAcademica, NivelFormacion
from app.infrastructure.database.models import CarreraAcademicaORM

class CarreraRepository(CarreraRepositoryPort):

    def __init__(self, db: Session):
        self.db = db

    def _to_domain(self, carrera_orm: CarreraAcademicaORM) -> CarreraAcademica:
        return CarreraAcademica(
            id=carrera_orm.id,
            nombre=carrera_orm.nombre,
            numero_creditos=carrera_orm.numero_creditos,
            numero_asignaturas=carrera_orm.numero_asignaturas,
            numero_semestres=carrera_orm.numero_semestres,
            nivel_formacion=NivelFormacion(carrera_orm.nivel_formacion.value),
            titulo=carrera_orm.titulo,
            valor_semestre=carrera_orm.valor_semestre,
            universidad=carrera_orm.universidad,
            es_acreditada=carrera_orm.es_acreditada,
            perfiles=carrera_orm.perfiles,
            area_conocimiento=carrera_orm.area_conocimiento,
            created_at=carrera_orm.created_at,
            updated_at=carrera_orm.updated_at
        )

    def _to_orm(self, carrera: CarreraAcademica) -> CarreraAcademicaORM:
        return CarreraAcademicaORM(
            id=carrera.id,
            nombre=carrera.nombre,
            numero_creditos=carrera.numero_creditos,
            numero_asignaturas=carrera.numero_asignaturas,
            numero_semestres=carrera.numero_semestres,
            nivel_formacion=carrera.nivel_formacion.value,
            titulo=carrera.titulo,
            valor_semestre=carrera.valor_semestre,
            universidad=carrera.universidad,
            es_acreditada=carrera.es_acreditada,
            perfiles=carrera.perfiles,
            area_conocimiento=carrera.area_conocimiento
        )

    def save(self, carrera: CarreraAcademica) -> CarreraAcademica:
        carrera_orm = self._to_orm(carrera)
        self.db.add(carrera_orm)
        self.db.commit()
        self.db.refresh(carrera_orm)
        return self._to_domain(carrera_orm)

    def find_by_id(self, id: int) -> Optional[CarreraAcademica]:
        carrera_orm = self.db.query(CarreraAcademicaORM).filter(CarreraAcademicaORM.id == id).first()
        if not carrera_orm:
            return None
        return self._to_domain(carrera_orm)

    def find_all(self) -> List[CarreraAcademica]:
        carreras_orm = self.db.query(CarreraAcademicaORM).all()
        return [self._to_domain(c) for c in carreras_orm]

    def find_by_nombre(self, nombre: str) -> Optional[CarreraAcademica]:
        carrera_orm = self.db.query(CarreraAcademicaORM).filter(CarreraAcademicaORM.nombre == nombre).first()
        if not carrera_orm:
            return None
        return self._to_domain(carrera_orm)

    def update(self, carrera: CarreraAcademica) -> CarreraAcademica:
        carrera_orm = self.db.query(CarreraAcademicaORM).filter(CarreraAcademicaORM.id == carrera.id).first()
        if not carrera_orm:
            return None

        carrera_orm.nombre = carrera.nombre
        carrera_orm.numero_creditos = carrera.numero_creditos
        carrera_orm.numero_asignaturas = carrera.numero_asignaturas
        carrera_orm.numero_semestres = carrera.numero_semestres
        carrera_orm.nivel_formacion = carrera.nivel_formacion.value
        carrera_orm.titulo = carrera.titulo
        carrera_orm.valor_semestre = carrera.valor_semestre
        carrera_orm.universidad = carrera.universidad
        carrera_orm.es_acreditada = carrera.es_acreditada
        carrera_orm.perfiles = carrera.perfiles
        carrera_orm.area_conocimiento = carrera.area_conocimiento

        self.db.commit()
        self.db.refresh(carrera_orm)
        return self._to_domain(carrera_orm)

    def delete(self, id: int) -> None:
        carrera_orm = self.db.query(CarreraAcademicaORM).filter(CarreraAcademicaORM.id == id).first()
        if carrera_orm:
            self.db.delete(carrera_orm)
            self.db.commit()