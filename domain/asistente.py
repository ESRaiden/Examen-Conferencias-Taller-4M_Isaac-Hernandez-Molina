from pydantic import BaseModel

class Asistente(BaseModel):
    evento: str
    nombre: str
    email: str

class UsuarioLogin(BaseModel):
    username: str
    password: str