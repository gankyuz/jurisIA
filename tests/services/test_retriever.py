from datetime import date

from src.models.jurisprudencia import Jurisprudencia
from src.services.ingestion import IngestionService
from src.services.retriever import RetrieverService


def test_retrieve():

    jurisprudencia = Jurisprudencia(
        numero_processo="0001111-00.2025.8.00.0000",
        tribunal="STJ",
        orgao_julgador="Turma Teste",
        relator="Teste",
        data_julgamento=date(2025,1,1),
        ementa="Dano moral consumidor",
        texto="""
        O consumidor sofreu dano moral devido a cobrança indevida.
        O tribunal reconheceu a responsabilidade da instituição financeira.
        """,
        url="teste"
    )


    ingestion = IngestionService()

    ingestion.process(
        jurisprudencia
    )


    retriever = RetrieverService()

    results = retriever.retrieve(
        "cobrança indevida consumidor"
    )


    assert len(results) > 0