from datetime import date

from src.models.jurisprudencia import Jurisprudencia
from src.services.ingestion import IngestionService
from src.database.repository import get_chunks_by_jurisprudencia


def test_ingestion():

    jurisprudencia = Jurisprudencia(
        numero_processo="0009999-00.2025.8.00.0000",
        tribunal="STJ",
        orgao_julgador="Primeira Turma",
        relator="Ministro Teste",
        data_julgamento=date(2025,1,1),
        ementa="Teste",
        texto="""
        Trata-se de uma decisão judicial fictícia.
        O tribunal analisou uma relação de consumo.
        Foi discutida a existência de dano moral.
        """,
        url="https://teste.com"
    )


    service = IngestionService()

    id_jurisprudencia = service.process(
        jurisprudencia
    )


    chunks = get_chunks_by_jurisprudencia(
        id_jurisprudencia
    )


    assert id_jurisprudencia is not None
    assert len(chunks) > 0