from unittest.mock import patch

from src.services.embedding import EmbeddingService


@patch("src.services.embedding.SentenceTransformer")
@patch("src.services.embedding.snapshot_download")
def test_embedding_carrega_modelo_somente_do_cache(snapshot, transformer):
    snapshot.return_value = "cache/modelo"

    EmbeddingService("modelo/teste")

    snapshot.assert_called_once_with(
        repo_id="modelo/teste",
        local_files_only=True,
    )
    transformer.assert_called_once_with(
        "cache/modelo",
        local_files_only=True,
    )
