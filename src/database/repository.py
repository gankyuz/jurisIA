from src.database.connection import get_connection
from src.models.jurisprudencia import Jurisprudencia

def save_jurisprudencia(jurisprudencia: Jurisprudencia) -> int:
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
                    url
                )
                VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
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
                )
            )

            id_jurisprudencia = cursor.fetchone()[0]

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

def search_similar_chunks(
    embedding: list[float],
    limit: int = 5
):

    conn = get_connection()

    try:
        with conn.cursor() as cursor:

            cursor.execute(
                """
                SELECT
                    id,
                    jurisprudencia_id,
                    texto,
                    1 - (embedding <=> %s) AS similarity
                FROM chunks
                ORDER BY embedding <=> %s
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