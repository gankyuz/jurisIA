# JurisIA

Chatbot de pesquisa jurisprudencial com RAG. A aplicação consulta embeddings no
PostgreSQL/pgvector, gera respostas com a API Groq e apresenta as decisões do
TJDFT utilizadas como fontes.

O repositório inclui um backup com:

- 200 jurisprudências;
- 4.375 chunks;
- embeddings BGE-M3 de 1.024 dimensões.

## Requisitos

- Python 3.11
- [uv](https://docs.astral.sh/uv/)
- Docker Desktop com Docker Compose
- chave da API Groq
- Bash ou Git Bash

## Executar

1. Clone o projeto e configure o ambiente:

```bash
git clone URL_DO_REPOSITORIO
cd jurisIA
cp .env.example .env
```

Preencha no `.env` as variáveis do PostgreSQL, pgAdmin e `GROQ_API_KEY`. Não
versione esse arquivo.

2. Instale as dependências e inicie os containers:

```bash
uv sync
docker compose up -d
```

3. Restaure o banco incluído no repositório:

```bash
db_user=$(docker exec jurisia-postgres printenv POSTGRES_USER)
db_name=$(docker exec jurisia-postgres printenv POSTGRES_DB)

MSYS_NO_PATHCONV=1 docker cp \
  data/backups/jurisiadb.dump \
  jurisia-postgres:/tmp/jurisiadb.dump

MSYS_NO_PATHCONV=1 docker exec -it jurisia-postgres \
  pg_restore -U "$db_user" -d "$db_name" -v /tmp/jurisiadb.dump
```

Se o banco já estiver preenchido, acrescente `--clean --if-exists` ao
`pg_restore`.

4. Baixe o modelo de embeddings e inicie a aplicação:

```bash
uv run hf download BAAI/bge-m3
uv run streamlit run app/app.py --server.port 8501
```

Acesse [http://localhost:8501](http://localhost:8501). A primeira consulta pode
demorar enquanto o modelo é carregado na memória.

## pgAdmin

O pgAdmin fica disponível em
[http://localhost:5050](http://localhost:5050).

Ao registrar o servidor, use:

```text
Host: postgres
Porta: 5432
Database: valor de POSTGRES_DB
Usuário: valor de POSTGRES_USER
Senha: valor de POSTGRES_PASSWORD
```

## Criar um novo backup

```bash
db_user=$(docker exec jurisia-postgres printenv POSTGRES_USER)
db_name=$(docker exec jurisia-postgres printenv POSTGRES_DB)
backup_file="data/backups/jurisiadb-$(date +%Y%m%d-%H%M%S).dump"

MSYS_NO_PATHCONV=1 docker exec jurisia-postgres \
  pg_dump -U "$db_user" -d "$db_name" -Fc -f /tmp/jurisiadb.dump

MSYS_NO_PATHCONV=1 docker cp \
  jurisia-postgres:/tmp/jurisiadb.dump "$backup_file"

echo "Backup salvo em $backup_file"
```

Backups com timestamp são ignorados pelo Git. Somente
`data/backups/jurisiadb.dump` é o backup canônico do projeto.

## Testes

```bash
uv run pytest
uv run ruff check .
```

O fluxo técnico de API, normalização, banco, chunking, embeddings, busca
semântica e geração está resumido em [docs/README.md](docs/README.md).
