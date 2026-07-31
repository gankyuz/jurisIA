import argparse
import json
from datetime import datetime
from pathlib import Path

from src.models.jurisprudencia import Jurisprudencia
from src.services.ingestion import IngestionService


def load_jurisprudencia(path: Path) -> Jurisprudencia:
    # Converte o formato bruto do TJDFT para o modelo comum da aplicação.
    data = json.loads(path.read_text(encoding="utf-8"))
    external_id = data.get("uuid", "")
    data_julgamento = datetime.fromisoformat(
        data["data_julgamento"].replace("Z", "+00:00")
    ).date()

    texto = "\n\n".join(
        parte
        for parte in (
            f"EMENTA\n{data.get('ementa', '')}",
            f"DECISÃO\n{data.get('decisao', '')}",
        )
        if parte.strip()
    )

    return Jurisprudencia(
        numero_processo=data.get("processo", ""),
        tribunal="TJDFT",
        orgao_julgador=data.get("orgao", ""),
        relator=data.get("relator", ""),
        data_julgamento=data_julgamento,
        ementa=data.get("ementa", ""),
        texto=texto,
        url=f"https://jurisdf.tjdft.jus.br/acordaos/{external_id}",
        external_id=external_id,
    )


def ingest_directory(
    input_dir: Path,
    limit: int,
    service: IngestionService | None = None,
    batch_size: int = 10,
) -> int:
    ingestion = service or IngestionService()
    paths = sorted(input_dir.glob("*.json"))[:limit]

    # A implementação real processa lotes; o fallback mantém testes simples.
    if hasattr(ingestion, "process_many"):
        imported = 0
        for start in range(0, len(paths), batch_size):
            batch_paths = paths[start : start + batch_size]
            documents = [load_jurisprudencia(path) for path in batch_paths]
            imported += ingestion.process_many(documents)
            end = start + len(batch_paths)
            print(f"[{end}/{len(paths)}] lote processado", flush=True)

        return imported

    imported = 0
    for index, path in enumerate(paths, start=1):
        jurisprudencia_id = ingestion.process(load_jurisprudencia(path))
        if jurisprudencia_id:
            imported += 1
        print(f"[{index}/{len(paths)}] {path.name}")

    return imported


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, default=Path("data/raw/tjdft"))
    parser.add_argument("--limit", type=int, default=10)
    args = parser.parse_args()

    total = ingest_directory(args.input, args.limit)
    print(f"{total} jurisprudências processadas")


if __name__ == "__main__":
    main()
