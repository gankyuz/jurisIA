from src.models.jurisprudencia import Jurisprudencia
from src.services.chunker import ChunkerService
from src.services.embedding import EmbeddingService
from src.database.repository import (
    save_jurisprudencia,
    save_chunk
)


class IngestionService:

    def __init__(self):

        self.chunker = ChunkerService()
        self.embedding = EmbeddingService()


    def process(
        self,
        jurisprudencia: Jurisprudencia
    ) -> int:

        #salva documento original
        jurisprudencia_id = save_jurisprudencia(
            jurisprudencia
        )


        #cria chunks
        chunks = self.chunker.split_text(
            jurisprudencia.texto,
            jurisprudencia_id
        )


        #gera embeddings e salva chunks
        for chunk in chunks:

            chunk = self.embedding.embed_chunks(
                chunk
            )

            save_chunk(chunk)


        return jurisprudencia_id