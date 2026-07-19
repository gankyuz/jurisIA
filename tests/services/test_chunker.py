from src.services.chunker import ChunkerService


def test_split_text():

    service = ChunkerService(
        chunk_size=10,
        overlap=2
    )

    texto = "abcdefghijklmnopqrstuvwxyz"

    chunks = service.split_text(
        texto,
        jurisprudencia_id=1
    )

    assert len(chunks) > 1

    assert chunks[0].ordem == 0
    assert chunks[1].ordem == 1

    assert chunks[0].jurisprudencia_id == 1