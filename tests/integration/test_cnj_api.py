from src.clients.cnj_client import CNJClient

def test_cnj_search():
    client = CNJClient()
    response = client.search({
        "query": {
            "match_all": {}
        },
        "size": 1
    })

    processo = response["hits"]["hits"][0]["_source"]

    print("\n=== PROCESSO ===")
    print("ID:", processo["id"])
    print("Tribunal:", processo["tribunal"])
    print("Número:", processo["numeroProcesso"])
    print("Classe:", processo["classe"]["nome"])
    print("Sistema:", processo["sistema"]["nome"])
    print("Órgão:", processo["orgaoJulgador"]["nome"])

    print("\n=== ASSUNTOS ===")
    for assunto in processo["assuntos"]:
        print("-", assunto["nome"])

    print("\n=== ÚLTIMOS MOVIMENTOS ===")
    for movimento in processo["movimentos"][-5:]:
        print(
            movimento["dataHora"],
            "-",
            movimento["nome"]
        )