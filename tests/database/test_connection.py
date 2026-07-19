from src.database.connection import get_connection

def test_connection():
    conn = get_connection()

    assert conn is not None

    with conn.cursor() as cursor:
        cursor.execute("SELECT version();")
        result = cursor.fetchone()

    assert result is not None

    conn.close()