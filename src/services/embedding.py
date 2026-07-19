from sentence_transformers import SentenceTransformer
from src.models.chunk import Chunk

class EmbeddingService:

    def __init__(self, model_name: str = "BAAI/bge-m3"):

        self.model = SentenceTransformer(model_name)

    def generate_embeddings(self, text: str) -> list[float]:

        embedding = self.model.encode(text, normalize_embeddings=True)

        return embedding.tolist()
    
    def embed_chunks(self, chunk: Chunk) -> Chunk:

        chunk.embeddings = self.generate_embeddings(chunk.texto)

        return chunk