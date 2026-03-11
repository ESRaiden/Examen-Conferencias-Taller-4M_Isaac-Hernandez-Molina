import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="db_conferencias"
    )

def guardar_asistente(evento, nombre, email):
    conn = get_connection()
    cursor = conn.cursor()
    sql = "INSERT INTO asistentes (evento, nombre, email) VALUES (%s, %s, %s)"
    cursor.execute(sql, (evento, nombre, email))
    conn.commit()
    asistente_id = cursor.lastrowid
    cursor.close()
    conn.close()
    return asistente_id

def obtener_asistentes():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM asistentes")
    resultados = cursor.fetchall()
    cursor.close()
    conn.close()
    return resultados

def obtener_usuario(username):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM usuarios WHERE username = %s", (username,))
    user = cursor.fetchone()
    cursor.close()
    conn.close()
    return user