from infrastructure.mysql_repository import guardar_asistente, obtener_asistentes
from infrastructure.rabbitmq_publisher import publicar_evento_asistente

def registrar_nuevo_asistente(evento, nombre, email):
    asistente_id = guardar_asistente(evento, nombre, email)
    data = {"id": asistente_id, "evento": evento, "nombre": nombre, "email": email}
    publicar_evento_asistente(data)
    return data

def listar_asistentes():
    return obtener_asistentes()