from abc import ABC, abstractmethod
from typing import List, Optional
from app.domain.models.carrera_academica import CarreraAcademica

class CarreraRepositoryPort(ABC):

    @abstractmethod
    def save(self, carrera: CarreraAcademica) -> CarreraAcademica:
        pass

    @abstractmethod
    def find_by_id(self, id: int) -> Optional[CarreraAcademica]:
        pass

    @abstractmethod
    def find_all(self) -> List[CarreraAcademica]:
        pass

    @abstractmethod
    def find_by_nombre(self, nombre: str) -> Optional[CarreraAcademica]:
        pass

    @abstractmethod
    def update(self, carrera: CarreraAcademica) -> CarreraAcademica:
        pass

    @abstractmethod
    def delete(self, id: int) -> None:
        pass