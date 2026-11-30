from typing import List
from app.application.ports.carrera_repository import CarreraRepositoryPort
from app.domain.models.carrera_academica import CarreraAcademica
from app.domain.models.usuario import Usuario, Rol
from app.domain.exceptions.exceptions import (
    CarreraNoEncontrada,
    NombreCarreraYaExiste,
    OperacionNoPermitida
)
from app.entrypoints.api.schemas.carrera_schemas import CarreraCreate, CarreraUpdate

class CarreraService:

    def __init__(self, carrera_repo: CarreraRepositoryPort):
        self.carrera_repo = carrera_repo

    def crear_carrera(self, data: CarreraCreate, current_user: Usuario) -> CarreraAcademica:
        if current_user.rol != Rol.ADMIN:
            raise OperacionNoPermitida("Solo un administrador puede crear carreras académicas")

        if self.carrera_repo.find_by_nombre(data.nombre):
            raise NombreCarreraYaExiste(data.nombre)

        carrera = CarreraAcademica(
            id=None,
            nombre=data.nombre,
            numero_creditos=data.numero_creditos,
            numero_asignaturas=data.numero_asignaturas,
            numero_semestres=data.numero_semestres,
            nivel_formacion=data.nivel_formacion,
            titulo=data.titulo,
            valor_semestre=data.valor_semestre,
            universidad=data.universidad,
            es_acreditada=data.es_acreditada,
            perfiles=data.perfiles,
            area_conocimiento=data.area_conocimiento
        )
        return self.carrera_repo.save(carrera)

    def obtener_por_id(self, id: int) -> CarreraAcademica:
        carrera = self.carrera_repo.find_by_id(id)
        if not carrera:
            raise CarreraNoEncontrada(id)
        return carrera

    def listar_carreras(self) -> List[CarreraAcademica]:
        return self.carrera_repo.find_all()

    def actualizar_carrera(self, id: int, data: CarreraUpdate, current_user: Usuario) -> CarreraAcademica:
        if current_user.rol != Rol.ADMIN:
            raise OperacionNoPermitida("Solo un administrador puede actualizar carreras académicas")

        carrera = self.obtener_por_id(id)

        if data.nombre is not None and data.nombre != carrera.nombre:
            if self.carrera_repo.find_by_nombre(data.nombre):
                raise NombreCarreraYaExiste(data.nombre)
            carrera.nombre = data.nombre

        if data.numero_creditos is not None:
            carrera.numero_creditos = data.numero_creditos
        if data.numero_asignaturas is not None:
            carrera.numero_asignaturas = data.numero_asignaturas
        if data.numero_semestres is not None:
            carrera.numero_semestres = data.numero_semestres
        if data.nivel_formacion is not None:
            carrera.nivel_formacion = data.nivel_formacion
        if data.titulo is not None:
            carrera.titulo = data.titulo
        if data.valor_semestre is not None:
            carrera.valor_semestre = data.valor_semestre
        if data.universidad is not None:
            carrera.universidad = data.universidad
        if data.es_acreditada is not None:
            carrera.es_acreditada = data.es_acreditada
        if data.perfiles is not None:
            carrera.perfiles = data.perfiles
        if data.area_conocimiento is not None:
            carrera.area_conocimiento = data.area_conocimiento

        return self.carrera_repo.update(carrera)

    def eliminar_carrera(self, id: int, current_user: Usuario) -> None:
        if current_user.rol != Rol.ADMIN:
            raise OperacionNoPermitida("Solo un administrador puede eliminar carreras académicas")

        self.obtener_por_id(id)  # Verifica que exista
        self.carrera_repo.delete(id)