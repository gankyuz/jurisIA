from sentence_transformers import SentenceTransformer
from huggingface_hub import snapshot_download

from src.models.chunk import Chunk


class EmbeddingService:

    def __init__(self, model_name: str = "BAAI/bge-m3"):
        # Usa o snapshot local para evitar chamadas ao Hugging Face no chat.
        model_path = snapshot_download(
            repo_id=model_name,
            local_files_only=True,
        )
        self.model = SentenceTransformer(
            model_path,
            local_files_only=True,
        )

    def generate_embeddings(self, text: str) -> list[float]:

        embedding = self.model.encode(text, normalize_embeddings=True)

        return embedding.tolist()
    
    def embed_many(self, chunks: list[Chunk]) -> list[Chunk]:
        if not chunks:
            return []

        # Uma chamada em lote aproveita melhor a CPU do que uma por chunk.
        embeddings = self.model.encode(
            [chunk.texto for chunk in chunks],
            normalize_embeddings=True,
        )

        for chunk, embedding in zip(chunks, embeddings):
            chunk.embeddings = embedding.tolist()

        return chunks
