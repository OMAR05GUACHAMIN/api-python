from pydantic import BaseModel

class Contacto(BaseModel):
    id: int
    nombre: str
    telefono: str
    email: str
