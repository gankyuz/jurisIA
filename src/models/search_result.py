from dataclasses import dataclass
from datetime import date


@dataclass
class SearchResult:
    chunk_id: int
    jurisprudencia_id: int
    texto: str
    similaridade: float
    numero_processo: str
    tribunal: str
    orgao_julgador: str
    relator: str
    data_julgamento: date
    url: str
