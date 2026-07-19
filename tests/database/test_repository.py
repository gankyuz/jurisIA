from datetime import date

from src.database.repository import (
    save_jurisprudencia,
    get_jurisprudencia_by_id,
    get_all_jurisprudencias,
    delete_jurisprudencia,
    save_chunk
)

from src.models.jurisprudencia import Jurisprudencia
from src.models.chunk import Chunk


def create_test_jurisprudencia():

    return Jurisprudencia(
        numero_processo="0001234-56.2025.8.00.0000",
        tribunal="STJ",
        orgao_julgador="Terceira Turma",
        relator="Ministro Teste",
        data_julgamento=date(2025, 1, 10),
        ementa="Ementa de teste",
        texto="Texto da jurisprudência de teste",
        url="https://teste.com"
    )


def test_save_jurisprudencia():

    jurisprudencia = create_test_jurisprudencia()

    id_jurisprudencia = save_jurisprudencia(jurisprudencia)

    assert id_jurisprudencia is not None


def test_get_jurisprudencia_by_id():

    jurisprudencia = create_test_jurisprudencia()

    id_jurisprudencia = save_jurisprudencia(jurisprudencia)

    resultado = get_jurisprudencia_by_id(id_jurisprudencia)

    assert resultado is not None
    assert resultado.numero_processo == jurisprudencia.numero_processo
    assert resultado.tribunal == jurisprudencia.tribunal


def test_get_all_jurisprudencias():

    resultado = get_all_jurisprudencias()

    assert isinstance(resultado, list)


def test_delete_jurisprudencia():

    jurisprudencia = create_test_jurisprudencia()

    id_jurisprudencia = save_jurisprudencia(jurisprudencia)

    delete_jurisprudencia(id_jurisprudencia)

    resultado = get_jurisprudencia_by_id(id_jurisprudencia)

    assert resultado is None

def test_save_chunk():
    jurisprudencia = create_test_jurisprudencia()

    id_jurisprudencia = save_jurisprudencia(jurisprudencia)
    chunk = Chunk(
        jurisprudencia_id=id_jurisprudencia,
        ordem=0,
        texto="Trecho da decisão judicial.",
        embeddings=None
    )

    id_chunk = save_chunk(chunk)

    assert id_chunk is not None