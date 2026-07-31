from src.services.embedding import EmbeddingService
from src.database.repository import search_similar_chunks
from src.models.search_result import SearchResult


class RetrieverService:

    def __init__(self, embedding=None):

        self.embedding = embedding or EmbeddingService()


    def retrieve(
        self,
        query: str,
        limit: int = 5
    ):

        # Pergunta e chunks precisam usar o mesmo modelo de embeddings.
        query_embedding = self.embedding.generate_embeddings(
            query
        )

        results = search_similar_chunks(
            query_embedding,
            limit
        )

        return [
            SearchResult(
                chunk_id=row[0],
                jurisprudencia_id=row[1],
                texto=row[2],
                similaridade=float(row[3]),
                numero_processo=row[4],
                tribunal=row[5],
                orgao_julgador=row[6],
                relator=row[7],
                data_julgamento=row[8],
                url=row[9],
            )
            for row in results
        ]
