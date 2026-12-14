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
versione esse arquivo. O modelo da Groq pode ser trocado em `GROQ_MODEL`
(padrão: `openai/gpt-oss-120b`), sem alterar o código.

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

## HTTPS com Nginx

O Nginx funciona como proxy reverso para o Streamlit e redireciona todo acesso
HTTP para HTTPS. O serviço fica em um profile separado para que o ambiente
normal continue iniciando mesmo quando ainda não houver certificados.

1. Defina no `.env` o domínio que aponta para este servidor:

```dotenv
DOMAIN=app.exemplo.com
```

2. Coloque o certificado e a chave privada nestes caminhos (eles são ignorados
pelo Git):

```text
certs/fullchain.pem
certs/privkey.pem
```

Em produção, use os arquivos emitidos para o domínio por uma autoridade como
Let's Encrypt. Para desenvolvimento local, podem ser usados certificados do
`mkcert` para `localhost`, copiados para os nomes acima.

3. Inicie o Streamlit aceitando conexões vindas do container do Nginx:

```bash
uv run streamlit run app/app.py --server.address 0.0.0.0 --server.port 8501
```

4. Em outro terminal, inicie o proxy HTTPS:

```bash
docker compose --profile https up -d nginx
```

A aplicação estará em `https://DOMINIO`. As portas 80 e 443 precisam estar
liberadas no firewall. Para verificar a configuração carregada:

```bash
docker compose --profile https exec nginx nginx -t
```

## pgAdmin

O pgAdmin fica disponível em
[http://localhost:5050](http://localhost:5050).

O pgAdmin e o PostgreSQL (porta 5433) escutam apenas em `127.0.0.1`, para não
ficarem expostos na internet. Em um servidor remoto, acesse-os por túnel SSH:

```bash
ssh -i CHAVE -L 5050:localhost:5050 -L 5433:localhost:5433 usuario@SERVIDOR
```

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
