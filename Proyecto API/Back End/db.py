# Conexion a PostgreSQL usando psycopg2
# Este modulo se encarga de conectar y ejecutar consultas

import psycopg2
from psycopg2.extras import RealDictCursor
from config import DB_CONFIG


def get_connection():
    """
    Crea y devuelve una conexion a PostgreSQL.
    RealDictCursor devuelve las filas como diccionarios,
    asi es mas facil convertir a JSON despues.
    """
    conn = psycopg2.connect(
        host=DB_CONFIG["host"],
        port=DB_CONFIG["port"],
        database=DB_CONFIG["database"],
        user=DB_CONFIG["user"],
        password=DB_CONFIG["password"],
        cursor_factory=RealDictCursor  # <-- Devuelve dicts en vez de tuplas
    )
    return conn


def query(sql, params=None):
    """
    Ejecuta una consulta SQL y devuelve los resultados.
    - sql: la consulta con placeholders %s
    - params: tupla de valores para los placeholders
    Ejemplo: query("SELECT * FROM tabla WHERE id = %s", (1,))
    """
    conn = get_connection()
    try:
        with conn:
            with conn.cursor() as cur:
                cur.execute(sql, params)
                # Si la consulta devuelve filas (SELECT), las retorna
                if cur.description:
                    return cur.fetchall()
                # Si no (INSERT, UPDATE, DELETE), retorna None
                return None
    finally:
        conn.close()
