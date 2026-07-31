from ftfy import fix_text

from src.models.tjdft import TJDFTDocument


class TJDFTParser:
    @staticmethod
    def _fix_encoding(value: str | None) -> str:
        if not value:
            return ""

        return fix_text(value)

    @staticmethod
    def parse(registro: dict) -> TJDFTDocument:

        return TJDFTDocument(
            uuid=registro.get("uuid"),
            processo=TJDFTParser._fix_encoding(registro.get("processo")),
            relator=TJDFTParser._fix_encoding(registro.get("nomeRelator")),
            orgao=TJDFTParser._fix_encoding(
                registro.get("descricaoOrgaoJulgador") or registro.get("descricaoOrgao")
            ),
            ementa=TJDFTParser._fix_encoding(registro.get("ementa")),
            decisao=TJDFTParser._fix_encoding(
                registro.get("decisao") or registro.get("inteiroTeor")
            ),
            data_julgamento=TJDFTParser._fix_encoding(
                registro.get("dataJulgamento") or registro.get("dataPublicacao")
            ),
        )
