from dataclasses import asdict

from src.ingest.tjdft_ingestion_pipeline import TJDFTPipeline
from src.models.tjdft_parser import TJDFTParser
from src.utils.html_cleaner import HTMLCleaner


class FakeClient:
    def __init__(self, total: int):
        self.registros = [
            {
                "uuid": str(indice),
                "processo": f"processo-{indice}",
                "nomeRelator": "Relator",
                "descricaoOrgaoJulgador": "Órgão",
                "ementa": "<p>Ementa</p>",
                "decisao": "<p>Decisão</p>",
                "dataJulgamento": "2026-01-01",
            }
            for indice in range(total)
        ]

    def search(self, query: str, pagina: int, tamanho: int) -> dict:
        inicio = pagina * tamanho
        return {"registros": self.registros[inicio : inicio + tamanho]}


class MemoryStorage:
    def __init__(self):
        self.documents = []

    def save(self, document) -> None:
        self.documents.append(asdict(document))


def test_pipeline_salva_limite_com_paginacao_e_limpeza():
    storage = MemoryStorage()
    pipeline = TJDFTPipeline(
        client=FakeClient(total=230),
        parser=TJDFTParser(),
        cleaner=HTMLCleaner(),
        storage=storage,
    )

    salvos = pipeline.run(
        query="horas extras",
        tamanho=50,
        limite=175,
    )

    assert salvos == 175
    assert len(storage.documents) == 175
    assert storage.documents[-1]["uuid"] == "174"
    assert storage.documents[0]["ementa"] == "Ementa"
    assert storage.documents[0]["decisao"] == "Decisão"


def test_pipeline_para_quando_nao_ha_mais_resultados():
    storage = MemoryStorage()
    pipeline = TJDFTPipeline(
        client=FakeClient(total=12),
        parser=TJDFTParser(),
        cleaner=HTMLCleaner(),
        storage=storage,
    )

    assert pipeline.run(query="teste", tamanho=10, limite=200) == 12


def test_pipeline_ignora_uuid_repetido():
    storage = MemoryStorage()
    client = FakeClient(total=12)
    client.registros[10]["uuid"] = client.registros[9]["uuid"]
    pipeline = TJDFTPipeline(
        client=client,
        parser=TJDFTParser(),
        cleaner=HTMLCleaner(),
        storage=storage,
    )

    assert pipeline.run(query="teste", tamanho=10, limite=200) == 11
