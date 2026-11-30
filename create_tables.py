from app.infrastructure.database.database import Base, engine
from app.infrastructure.database.models import UsuarioORM, CarreraAcademicaORM

print("Creando tablas...")
Base.metadata.create_all(bind=engine)
print("¡Tablas creadas exitosamente!")