from src.models.chunk import Chunk

class ChunkerService:
    def __init__(self, chunk_size: int = 1000, overlap: int = 200):
        self.chunk_size = chunk_size
        self.overlap = overlap


    def split_text(self, texto: str, jurisprudencia_id: int) -> list[Chunk]:
        chunks = []
        inicio = 0
        ordem = 0

        while inicio < len(texto):
            fim = (inicio + self.chunk_size)

            trecho = texto[inicio:fim]

            chunk = Chunk(
                jurisprudencia_id=jurisprudencia_id,
                ordem=ordem,
                texto=trecho
            )

            chunks.append(chunk)

            ordem += 1

            inicio += self.chunk_size - self.overlap

        return chunks