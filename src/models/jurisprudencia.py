from dataclasses import dataclass
from datetime import date


@dataclass
class Jurisprudencia:
    numero_processo: str
    tribunal: str
    orgao_julgador: str
    relator: str
    data_julgamento: date
    ementa: str
    texto: str
    url: str
    external_id: str = ""
