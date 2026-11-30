from dataclasses import dataclass
from datetime import datetime
from typing import Optional
from enum import Enum

class Rol(str, Enum):
    ADMIN = "admin"
    USER = "user"

@dataclass
class Usuario:
    id: Optional[int]
    nombre: str
    email: str
    password: str
    rol: Rol
    activo: bool = True
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None