from src.clients.tjdft_client import TJDFTClient
from src.models.tjdft_parser import TJDFTParser
from src.storage.json_storage import JSONStorage
from src.utils.html_cleaner import HTMLCleaner


class TJDFTPipeline:
    def __init__(
        self,
        client: TJDFTClient,
        parser: TJDFTParser,
        cleaner: HTMLCleaner,
        storage: JSONStorage,
    ):
        self.client = client
        self.parser = parser
        self.cleaner = cleaner
        self.storage = storage

    def run(
        self,
        query: str,
        pagina: int = 0,
        tamanho: int = 40,
        limite: int = 200,
    ) -> int:
        salvos = 0
        uuids = set()

        while salvos < limite:
            dados = self.client.search(
                query=query,
                pagina=pagina,
                tamanho=tamanho,
            )
            registros = dados.get("registros", [])

            if not registros:
                break

            for registro in registros:
                uuid = registro.get("uuid")
                if not uuid or uuid in uuids:
                    continue

                uuids.add(uuid)
                jurisprudencia = self.parser.parse(registro)
                jurisprudencia.ementa = self.cleaner.clean(jurisprudencia.ementa)
                jurisprudencia.decisao = self.cleaner.clean(jurisprudencia.decisao)
                self.storage.save(jurisprudencia)
                salvos += 1

                if salvos == limite:
                    break

            pagina += 1

        return salvos
