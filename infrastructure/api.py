from fastapi import FastAPI, HTTPException
from domain.asistente import Asistente, UsuarioLogin
from application.registrar_asistente import registrar_nuevo_asistente, listar_asistentes
from application.autenticacion import autenticar_usuario

app = FastAPI(title="API Conferencias")

@app.post("/login")
def login(user: UsuarioLogin):
    if autenticar_usuario(user.username, user.password):
        return {"mensaje": "Login exitoso", "token": "token-12345"}
    raise HTTPException(status_code=401, detail="Credenciales incorrectas")

@app.post("/asistentes")
def crear_asistente(asistente: Asistente):
    nuevo = registrar_nuevo_asistente(asistente.evento, asistente.nombre, asistente.email)
    return {"mensaje": "Asistente registrado exitosamente", "data": nuevo}

@app.get("/asistentes")
def obtener_todos_asistentes():
    return {"asistentes": listar_asistentes()}