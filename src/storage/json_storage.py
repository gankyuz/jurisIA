from pathlib import Path
from dataclasses import asdict
import json

from src.models.tjdft import TJDFTDocument

class JSONStorage:
    def __init__(self, output_dir: Path):
        self.output_dir = output_dir
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def save(self, document: TJDFTDocument):

        file = self.output_dir / f"{document.uuid}.json"

        with open(file, "w", encoding="utf-8") as f:
            json.dump(
                asdict(document),
                f,
                ensure_ascii=False,
                indent=4,
            )
            
    