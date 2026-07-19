import psycopg as pg
from psycopg import Connection
import os

def get_connection() -> Connection:
    return pg.connect(
        user=os.getenv("POSTGRES_USER"),
        password=os.getenv("POSTGRES_PASSWORD"),
        host=os.getenv("POSTGRES_HOST"),
        port=os.getenv("POSTGRES_PORT"),
        database=os.getenv("POSTGRES_DB")
    )
        
def close_connection(conn: Connection) -> None:
    conn.close()