from src.models.jurisprudencia import Jurisprudencia
from src.services.chunker import ChunkerService
from src.services.embedding import EmbeddingService
from src.database.repository import (
    save_jurisprudencia,
    save_chunk,
    save_chunks,
)


class IngestionService:

    def __init__(self, chunker=None, embedding=None):

        self.chunker = chunker or ChunkerService()
        self.embedding = embedding or EmbeddingService()


    def process(
        self,
        jurisprudencia: Jurisprudencia
    ) -> int:

        #salva documento original
        jurisprudencia_id = save_jurisprudencia(
            jurisprudencia
        )

        if jurisprudencia_id is None:
            return 0

        #cria chunks
        chunks = self.chunker.split_text(
            jurisprudencia.texto,
            jurisprudencia_id
        )


        #gera embeddings em lote e salva chunks
        for chunk in self.embedding.embed_many(chunks):
            save_chunk(chunk)


        return jurisprudencia_id

    def process_many(
        self,
        jurisprudencias: list[Jurisprudencia],
    ) -> int:
        chunks = []
        imported = 0

        # O insert idempotente ignora UUIDs que já existem no banco.
        for jurisprudencia in jurisprudencias:
            jurisprudencia_id = save_jurisprudencia(jurisprudencia)
            if jurisprudencia_id is None:
                continue

            imported += 1
            chunks.extend(
                self.chunker.split_text(
                    jurisprudencia.texto,
                    jurisprudencia_id,
                )
            )

        # Gera e persiste todos os vetores do lote em uma única etapa.
        save_chunks(self.embedding.embed_many(chunks))
        return imported
