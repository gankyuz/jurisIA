from typing import Any
import requests

class TJDFTClient:
    
    # Endpoint público usado para pesquisar decisões no JurisDF.
    BASE_URL = "https://jurisdf.tjdft.jus.br/api/v1"
    
    def search(self, query: str, pagina: int = 0, tamanho: int = 10,) -> dict[str, Any]:
        
        payload = {
            "query": query,
            "pagina": pagina,
            "tamanho": tamanho,
        }
        
        response = requests.post(f"{self.BASE_URL}/pesquisa",
                                 json=payload,
                                 timeout=30,)
        
        response.raise_for_status()
        response.encoding = "utf-8"
        return response.json()
