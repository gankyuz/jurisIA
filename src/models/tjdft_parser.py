from src.models.tjdft import TJDFTDocument


class TJDFTParser:
    @staticmethod
    def parse(registro: dict) -> TJDFTDocument:

        return TJDFTDocument(
            uuid=registro["uuid"],
            processo=registro["processo"],
            relator=registro["nomeRelator"],
            orgao=registro["descricaoOrgaoJulgador"],
            ementa=registro["ementa"],
            decisao=registro["decisao"],
            inteiro_teor_html=registro["inteiroTeorHtml"],
            data_julgamento=registro["dataJulgamento"],
        )
