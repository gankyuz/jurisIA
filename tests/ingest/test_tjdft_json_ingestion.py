import json

from src.ingest.tjdft_json_ingestion import ingest_directory, load_jurisprudencia


class FakeIngestionService:
    def __init__(self):
        self.documents = []

    def process(self, jurisprudencia) -> int:
        self.documents.append(jurisprudencia)
        return len(self.documents)


class FakeBatchIngestionService:
    def __init__(self):
        self.batch_sizes = []

    def process_many(self, jurisprudencias):
        self.batch_sizes.append(len(jurisprudencias))
        return len(jurisprudencias)


def write_document(path, uuid: str) -> None:
    path.write_text(
        json.dumps(
            {
                "uuid": uuid,
                "processo": f"processo-{uuid}",
                "relator": "Relator",
                "orgao": "1ª Turma Cível",
                "ementa": "Horas extras devidas.",
                "decisao": "Recurso provido.",
                "data_julgamento": "2026-06-10T03:00:00.000Z",
            },
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )


def test_load_jurisprudencia(tmp_path):
    path = tmp_path / "documento.json"
    write_document(path, "1")

    jurisprudencia = load_jurisprudencia(path)

    assert jurisprudencia.tribunal == "TJDFT"
    assert jurisprudencia.orgao_julgador == "1ª Turma Cível"
    assert jurisprudencia.data_julgamento.isoformat() == "2026-06-10"
    assert "EMENTA\nHoras extras devidas." in jurisprudencia.texto
    assert "DECISÃO\nRecurso provido." in jurisprudencia.texto


def test_ingest_directory_respeita_limite(tmp_path):
    for index in range(3):
        write_document(tmp_path / f"{index}.json", str(index))

    service = FakeIngestionService()

    assert ingest_directory(tmp_path, limit=2, service=service) == 2
    assert len(service.documents) == 2


def test_ingest_directory_processa_em_lotes(tmp_path):
    for index in range(5):
        write_document(tmp_path / f"{index}.json", str(index))

    service = FakeBatchIngestionService()

    assert ingest_directory(
        tmp_path,
        limit=5,
        service=service,
        batch_size=2,
    ) == 5
    assert service.batch_sizes == [2, 2, 1]
