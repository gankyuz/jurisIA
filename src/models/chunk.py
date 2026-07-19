from dataclasses import dataclass

@dataclass
class Chunk:
    jurisprudencia_id: int #qual decisão esse trecho pertence;
    ordem: int #posição do trecho dentro do documento;
    texto: str #conteúdo do trecho;
    embeddings: list[float] | None = None #vetor gerado pelo modelo de embeddings.