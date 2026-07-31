from src.database.connection import get_connection
from src.models.jurisprudencia import Jurisprudencia
from src.models.chunk import Chunk

def save_jurisprudencia(jurisprudencia: Jurisprudencia) -> int | None:
    conn = get_connection()

    try:
        with conn.cursor() as cursor:
            cursor.execute(
                """
                INSERT INTO jurisprudencias (
                    numero_processo,
                    tribunal,
                    orgao_julgador,
                    relator,
                    data_julgamento,
                    ementa,
                    texto,
                    url,
                    external_id
                )
                VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)
                ON CONFLICT (external_id) DO NOTHING
                RETURNING id;
                """,
                (
                    jurisprudencia.numero_processo,
                    jurisprudencia.tribunal,
                    jurisprudencia.orgao_julgador,
                    jurisprudencia.relator,
                    jurisprudencia.data_julgamento,
                    jurisprudencia.ementa,
                    jurisprudencia.texto,
                    jurisprudencia.url,
                    jurisprudencia.external_id or None,
                )
            )

            result = cursor.fetchone()
            id_jurisprudencia = result[0] if result else None

        conn.commit()

        return id_jurisprudencia

    finally:
        conn.close()

def get_jurisprudencia_by_id(id: int) -> Jurisprudencia | None:
    conn = get_connection()

    try:
        with conn.cursor() as cursor:
            cursor.execute(
                """
                SELECT
                    numero_processo,
                    tribunal,
                    orgao_julgador,
                    relator,
                    data_julgamento,
                    ementa,
                    texto,
                    url
                FROM jurisprudencias
                WHERE id = %s;
                """,
                (id,)
            )

            result = cursor.fetchone()

            if result is None:
                return None

            return Jurisprudencia(
                numero_processo=result[0],
                tribunal=result[1],
                orgao_julgador=result[2],
                relator=result[3],
                data_julgamento=result[4],
                ementa=result[5],
                texto=result[6],
                url=result[7],
            )

    finally:
        conn.close()

def get_all_jurisprudencias() -> list[Jurisprudencia]:

    conn = get_connection()

    try:
        with conn.cursor() as cursor:

            cursor.execute(
                """
                SELECT
                    numero_processo,
                    tribunal,
                    orgao_julgador,
                    relator,
                    data_julgamento,
                    ementa,
                    texto,
                    url
                FROM jurisprudencias;
                """
            )

            rows = cursor.fetchall()

            return [
                Jurisprudencia(
                    numero_processo=row[0],
                    tribunal=row[1],
                    orgao_julgador=row[2],
                    relator=row[3],
                    data_julgamento=row[4],
                    ementa=row[5],
                    texto=row[6],
                    url=row[7],
                )
                for row in rows
            ]

    finally:
        conn.close()


def delete_jurisprudencia(id: int) -> None:

    conn = get_connection()

    try:
        with conn.cursor() as cursor:

            cursor.execute(
                """
                DELETE FROM jurisprudencias
                WHERE id = %s;
                """,
                (id,)
            )

        conn.commit()

    finally:
        conn.close()

#CHUNKS

def save_chunk(chunk: Chunk) -> int:

    conn = get_connection()

    try:
        with conn.cursor() as cursor:

            cursor.execute(
                """
                INSERT INTO chunks (
                    jurisprudencia_id,
                    ordem,
                    texto,
                    embedding
                )
                VALUES (%s,%s,%s,%s)
                RETURNING id;
                """,
                (
                    chunk.jurisprudencia_id,
                    chunk.ordem,
                    chunk.texto,
                    chunk.embeddings,
                )
            )

            id_chunk = cursor.fetchone()[0]

        conn.commit()

        return id_chunk

    finally:
        conn.close()


def save_chunks(chunks: list[Chunk]) -> None:
    if not chunks:
        return

    conn = get_connection()

    try:
        with conn.cursor() as cursor:
            cursor.executemany(
                """
                INSERT INTO chunks (
                    jurisprudencia_id,
                    ordem,
                    texto,
                    embedding
                )
                VALUES (%s,%s,%s,%s);
                """,
                [
                    (
                        chunk.jurisprudencia_id,
                        chunk.ordem,
                        chunk.texto,
                        chunk.embeddings,
                    )
                    for chunk in chunks
                ],
            )

        conn.commit()

    finally:
        conn.close()



def get_chunks_by_jurisprudencia(
    jurisprudencia_id: int
):

    conn = get_connection()

    try:
        with conn.cursor() as cursor:

            cursor.execute(
                """
                SELECT
                    id,
                    ordem,
                    texto
                FROM chunks
                WHERE jurisprudencia_id = %s
                ORDER BY ordem;
                """,
                (jurisprudencia_id,)
            )

            return cursor.fetchall()

    finally:
        conn.close()


# BUSCA VETORIAL

def format_vector(vector: list[float]) -> str:
    return "[" + ",".join(map(str, vector)) + "]"

def search_similar_chunks(
    embedding: list[float],
    limit: int = 5
):

    embedding = format_vector(embedding)

    conn = get_connection()

    try:
        with conn.cursor() as cursor:

            cursor.execute(
                """
                SELECT
                    melhores.id,
                    melhores.jurisprudencia_id,
                    melhores.texto,
                    melhores.similarity,
                    j.numero_processo,
                    j.tribunal,
                    j.orgao_julgador,
                    j.relator,
                    j.data_julgamento,
                    j.url
                FROM (
                    SELECT DISTINCT ON (jurisprudencia_id)
                        id,
                        jurisprudencia_id,
                        texto,
                        1 - (embedding <=> %s::vector) AS similarity
                    FROM chunks
                    ORDER BY
                        jurisprudencia_id,
                        embedding <=> %s::vector
                ) AS melhores
                JOIN jurisprudencias AS j
                    ON j.id = melhores.jurisprudencia_id
                ORDER BY similarity DESC
                LIMIT %s;
                """,
                (
                    embedding,
                    embedding,
                    limit
                )
            )

            return cursor.fetchall()

    finally:
        conn.close()


def set_external_id(
    numero_processo: str,
    external_id: str,
) -> bool:
    conn = get_connection()

    try:
        with conn.cursor() as cursor:
            cursor.execute(
                """
                UPDATE jurisprudencias
                SET external_id = %s
                WHERE numero_processo = %s
                  AND external_id IS NULL;
                """,
                (external_id, numero_processo),
            )
            updated = cursor.rowcount > 0

        conn.commit()
        return updated

    finally:
        conn.close()
