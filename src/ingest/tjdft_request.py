from pathlib import Path

from src.clients.tjdft_client import TJDFTClient
from src.models.tjdft_parser import TJDFTParser
from src.ingest.tjdft_ingestion_pipeline import TJDFTPipeline
from src.storage.json_storage import JSONStorage
from src.utils.html_cleaner import HTMLCleaner

def main() -> None:
    pipeline = TJDFTPipeline(
        client=TJDFTClient(),
        parser=TJDFTParser(),
        cleaner=HTMLCleaner(),
        storage=JSONStorage(Path("data/raw/tjdft")),
    )

    salvos = pipeline.run(query="horas extras", limite=200)
    print(f"{salvos} jurisprudências salvas em data/raw/tjdft")


if __name__ == "__main__":
    main()
