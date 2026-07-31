from src.models.chunk import Chunk
from src.services.embedding import EmbeddingService


class FakeModel:
    def encode(self, texts, normalize_embeddings):
        assert normalize_embeddings is True
        return [FakeEmbedding(index) for index, _ in enumerate(texts)]


class FakeEmbedding:
    def __init__(self, value):
        self.value = value

    def tolist(self):
        return [self.value]


def test_embed_many_processa_chunks_em_lote():
    service = object.__new__(EmbeddingService)
    service.model = FakeModel()
    chunks = [
        Chunk(jurisprudencia_id=1, ordem=0, texto="primeiro"),
        Chunk(jurisprudencia_id=1, ordem=1, texto="segundo"),
    ]

    result = service.embed_many(chunks)

    assert result[0].embeddings == [0]
    assert result[1].embeddings == [1]
