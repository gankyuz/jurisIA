from src.services.embedding import EmbeddingService


def test_generate_embedding():

    service = EmbeddingService()

    embedding = service.generate_embeddings(
        "O tribunal julgou procedente o pedido."
    )

    assert embedding is not None
    assert len(embedding) == 1024