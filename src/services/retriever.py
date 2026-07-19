from src.services.embedding import EmbeddingService
from src.database.repository import search_similar_chunks


class RetrieverService:

    def __init__(self):

        self.embedding = EmbeddingService()


    def retrieve(
        self,
        query: str,
        limit: int = 5
    ):

        query_embedding = self.embedding.generate_embeddings(
            query
        )

        results = search_similar_chunks(
            query_embedding,
            limit
        )

        return results