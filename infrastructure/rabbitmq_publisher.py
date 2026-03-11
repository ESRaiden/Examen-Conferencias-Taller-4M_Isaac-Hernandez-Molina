import pika
import json

def publicar_evento_asistente(asistente_data):
    connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
    channel = connection.channel()
    channel.queue_declare(queue='registro_asistentes')
    channel.basic_publish(
        exchange='',
        routing_key='registro_asistentes',
        body=json.dumps(asistente_data)
    )
    connection.close()