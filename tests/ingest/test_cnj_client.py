import requests
from src.clients.cnj_client import CNJClient

def test_cnj_client_creation():

    client = CNJClient()

    assert client.url is not None
    assert client.api_key is not None