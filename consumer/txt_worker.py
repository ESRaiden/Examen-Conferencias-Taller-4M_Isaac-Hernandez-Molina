import pika
import json

def procesar_mensaje(ch, method, properties, body):
    datos = json.loads(body)
    nombre_archivo = f"Pase_Entrada_{datos['nombre'].replace(' ', '_')}.txt"
    
    with open(nombre_archivo, "w") as f:
        f.write("=== PASE DE ENTRADA ===\n")
        f.write(f"Evento: {datos['evento']}\n")
        f.write(f"Asistente: {datos['nombre']}\n")
        f.write(f"Email: {datos['email']}\n")
        f.write("=======================\n")
    
    print(f"[x] Pase generado: {nombre_archivo}")

def iniciar_consumidor():
    connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
    channel = connection.channel()
    channel.queue_declare(queue='registro_asistentes')
    print(' [*] Esperando mensajes. Presiona CTRL+C para salir')
    channel.basic_consume(queue='registro_asistentes', on_message_callback=procesar_mensaje, auto_ack=True)
    channel.start_consuming()

if __name__ == '__main__':
    iniciar_consumidor()