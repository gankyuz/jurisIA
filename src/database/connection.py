import psycopg as pg
from psycopg import Connection
import os
from dotenv import load_dotenv

load_dotenv()

def get_connection() -> Connection:

    print(repr(os.getenv("POSTGRES_USER")))
    print(repr(os.getenv("POSTGRES_PASSWORD")))
    print(repr(os.getenv("POSTGRES_HOST")))
    print(repr(os.getenv("POSTGRES_PORT")))
    print(repr(os.getenv("POSTGRES_DB")))

    return pg.connect(
        user=os.getenv("POSTGRES_USER"),
        password=os.getenv("POSTGRES_PASSWORD"),
        host=os.getenv("POSTGRES_HOST"),
        port=os.getenv("POSTGRES_PORT"),
        dbname=os.getenv("POSTGRES_DB")
    )
        
def close_connection(conn: Connection) -> None:
    conn.close()