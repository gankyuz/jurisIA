from dataclasses import dataclass


@dataclass
class TJDFTDocument:
    uuid: str
    processo: str
    relator: str
    orgao: str
    ementa: str
    decisao: str
    data_julgamento: str = ""
    
    
    @property
    def texto(self) -> str:
        return f"""
            EMENTA

            {self.ementa}

            DECISÃO

            {self.decisao}
        """.strip()
