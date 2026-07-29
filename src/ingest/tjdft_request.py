from src.clients.tjdft_client import TJDFTClient

client = TJDFTClient()

dados = client.search("horas extras", tamanho=1)

print(dados["registros"][0]["ementa"])