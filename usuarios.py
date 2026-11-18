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
    

def alt_user(id: int, alt):
    with database.get_connection() as conexao:
        cursor = conexao.cursor()
        query = """UPDATE usuarios
            SET nome = ?
            WHERE id = ?
            """
        cursor.execute(query, (alt.nome, id))
        affected = cursor.rowcount
        conexao.commit()
        if affected:
            return True
        return False
    
def new_user(user) -> int:
    with database.get_connection() as conexao:
        cursor = conexao.cursor()
        cursor.execute("""INSERT INTO usuarios (nome) VALUES (?)""", (user.nome))
        conexao.commit()
        last_id = cursor.lastrowid
        return last_id