from src.models.tjdft_parser import TJDFTParser


def test_parser_corrige_texto_com_codificacao_incorreta():
    documento = TJDFTParser.parse(
        {
            "uuid": "1",
            "processo": "0700000-00.2026.8.07.0000",
            "nomeRelator": "JOÃƒO",
            "descricaoOrgaoJulgador": "1Âª TURMA CÃVEL",
            "ementa": "INDENIZAÃ‡ÃƒO",
            "decisao": "DECISÃƒO UNÃ‚NIME",
            "dataJulgamento": "2026-01-01",
        }
    )

    assert documento.relator == "JOÃO"
    assert documento.orgao == "1ª TURMA CÍVEL"
    assert documento.ementa == "INDENIZAÇÃO"
    assert documento.decisao == "DECISÃO UNÂNIME"
