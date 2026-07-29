import os
import requests
from dotenv import load_dotenv

load_dotenv()


class CNJClient:

    def __init__(self):

        self.url = os.getenv(
            "CNJ_API_URL"
        )

        self.api_key = os.getenv(
            "CNJ_API_TOKEN"
        )


    def search(
        self,
        term: str
    ) -> dict:

        headers = {
            "Authorization": f"APIKey {self.api_key}",
            "Content-Type": "application/json"
        }

        payload = {
            "query": {
                "match_all": {}
            },
            "size": 1
        }

        response = requests.post(
            self.url,
            headers=headers,
            json=payload,
            timeout=30
        )

        response.raise_for_status()

        return response.json()