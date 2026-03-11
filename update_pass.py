from application.autenticacion import pwd_context
from infrastructure.mysql_repository import get_connection


hash_correcto = pwd_context.hash("admin123")


conn = get_connection()
cursor = conn.cursor()
cursor.execute("UPDATE usuarios SET password_hash = %s WHERE username = 'isaac'", (hash_correcto,))
conn.commit()
cursor.close()
conn.close()

print("¡Contraseña de 'isaac' actualizada a 'admin123' con éxito!")