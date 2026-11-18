import database
from typing import Optional

def buscar_usuario(id: Optional[int] = None):
    query = """SELECT * FROM usuarios WHERE id = ?"""
    found = None
    with database.get_connection() as conexao:
        cursor = conexao.cursor()
        if id is not None:
            cursor.execute(query, (id,))
            found = cursor.fetchone()
        else:
            cursor.execute("SELECT * FROM usuarios")
            found = cursor.fetchall()
        return found

