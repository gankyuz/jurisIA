from src.models.chunk import Chunk
from langchain_text_splitters import RecursiveCharacterTextSplitter

class ChunkerService:
    def __init__(self, chunk_size: int = 1000, overlap: int = 200):
        # Prioriza fronteiras naturais antes de recorrer ao corte por caractere.
        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=overlap,
            separators=["\n\n", "\n", ". ", " ", ""],
        )


    def split_text(self, texto: str, jurisprudencia_id: int) -> list[Chunk]:
        return [
            Chunk(
                jurisprudencia_id=jurisprudencia_id,
                ordem=ordem,
                texto=trecho,
            )
            for ordem, trecho in enumerate(self.splitter.split_text(texto))
        ]
