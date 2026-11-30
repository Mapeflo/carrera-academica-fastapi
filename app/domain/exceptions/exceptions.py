# app/domain/exceptions/exceptions.py

class DomainException(Exception):
    """Excepción base del dominio"""
    def __init__(self, message: str):
        self.message = message
        super().__init__(self.message)


class NotFoundException(DomainException):
    """Se lanza cuando una entidad no existe"""
    pass


class AlreadyExistsException(DomainException):
    """Se lanza cuando se intenta crear algo que ya existe"""
    pass


class ValidationException(DomainException):
    """Se lanza cuando se viola una regla de negocio o validación del dominio"""
    pass


class UnauthorizedException(DomainException):
    """Se lanza cuando el usuario no está autenticado"""
    pass


class ForbiddenException(DomainException):
    """Se lanza cuando el usuario no tiene permisos para realizar la acción"""
    pass


# ==============================
# Excepciones específicas
# ==============================

class UsuarioNoEncontrado(NotFoundException):
    def __init__(self, identificador: str | int = None):
        message = "Usuario no encontrado"
        if identificador:
            message = f"Usuario con identificador '{identificador}' no encontrado"
        super().__init__(message)


class EmailYaRegistrado(AlreadyExistsException):
    def __init__(self, email: str):
        super().__init__(f"El email '{email}' ya está registrado")


class CredencialesInvalidas(UnauthorizedException):
    def __init__(self):
        super().__init__("Email o contraseña incorrectos")


class CarreraNoEncontrada(NotFoundException):
    def __init__(self, identificador: str | int = None):
        message = "Carrera académica no encontrada"
        if identificador:
            message = f"Carrera académica con identificador '{identificador}' no encontrada"
        super().__init__(message)


class NombreCarreraYaExiste(AlreadyExistsException):
    def __init__(self, nombre: str):
        super().__init__(f"Ya existe una carrera académica con el nombre '{nombre}'")


class OperacionNoPermitida(ForbiddenException):
    def __init__(self, message: str = "No tienes permisos para realizar esta operación"):
        super().__init__(message)