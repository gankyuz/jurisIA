from src.database.connection import get_connection


def create_schema():
    conn = get_connection()

    with conn.cursor() as cursor:

        # pgvector adiciona o tipo VECTOR e os operadores de distância.
        cursor.execute("""
            CREATE EXTENSION IF NOT EXISTS vector;
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS jurisprudencias (
                id SERIAL PRIMARY KEY,
                numero_processo TEXT,
                tribunal TEXT,
                orgao_julgador TEXT,
                relator TEXT,
                data_julgamento DATE,
                ementa TEXT,
                texto TEXT,
                url TEXT,
                external_id TEXT UNIQUE,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );
        """)

        cursor.execute("""
            ALTER TABLE jurisprudencias
            ADD COLUMN IF NOT EXISTS external_id TEXT;
        """)

        cursor.execute("""
            CREATE UNIQUE INDEX IF NOT EXISTS
                jurisprudencias_external_id_idx
            ON jurisprudencias (external_id);
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS chunks (
                id SERIAL PRIMARY KEY,
                jurisprudencia_id INTEGER REFERENCES jurisprudencias(id),
                ordem INTEGER,
                texto TEXT,
                embedding VECTOR(1024)
            );
        """)

    conn.commit()
    conn.close()


if __name__ == "__main__":
    create_schema()
