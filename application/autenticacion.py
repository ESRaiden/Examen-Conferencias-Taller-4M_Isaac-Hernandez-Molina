from passlib.context import CryptContext
from infrastructure.mysql_repository import obtener_usuario

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def autenticar_usuario(username, password):
    user = obtener_usuario(username)
    if not user:
        return False
    return pwd_context.verify(password, user['password_hash'])