from dataclasses import dataclass

@dataclass
class TJDFTDocument:
    uuid: str
    processo: str
    relator: str
    orgao: str
    ementa: str
    decisao: str
    inteiro_teor_html: str
    data_julgamento: str