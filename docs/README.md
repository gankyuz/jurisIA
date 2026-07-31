# Documentação Técnica

## Visão geral

O JurisIA implementa um fluxo RAG:

```text
API TJDFT
  -> JSON normalizado
  -> PostgreSQL
  -> chunks
  -> embeddings BGE-M3
  -> busca por similaridade
  -> prompt com fontes
  -> resposta Groq
  -> interface Streamlit
```

## 1. Coleta do TJDFT

`TJDFTClient` consulta `https://jurisdf.tjdft.jus.br/api/v1/pesquisa`.
`TJDFTPipeline` percorre as páginas, corrige caracteres, limpa HTML e salva um
JSON por UUID em `data/raw/tjdft`.

Os documentos guardam processo, relator, órgão, ementa, decisão, data e UUID.
O link público é montado como:

```text
https://jurisdf.tjdft.jus.br/acordaos/{uuid}
```

## 2. Normalização e idempotência

`tjdft_json_ingestion.py` converte cada JSON em `Jurisprudencia`, normaliza a
data e reúne ementa e decisão no texto pesquisável.

O UUID é salvo em `jurisprudencias.external_id`. O índice único dessa coluna
impede que uma nova execução duplique documentos e chunks.

Essa coleta e ingestão descrevem a construção e a manutenção da base. Para
testar a aplicação, restaure o dump fornecido conforme o README principal.

## 3. PostgreSQL e pgvector

`connection.py` lê a conexão do `.env`. `schema.py` cria:

- extensão `vector`;
- tabela `jurisprudencias`, com metadados e texto original;
- tabela `chunks`, ligada à jurisprudência e com `VECTOR(1024)`.

`repository.py` concentra inserts, consultas e busca vetorial. PostgreSQL e
pgAdmin são iniciados pelo `docker-compose.yml` e usam volumes persistentes.

## 4. Chunking

`ChunkerService` usa `RecursiveCharacterTextSplitter` com:

- tamanho padrão de 1.000 caracteres;
- sobreposição de 200 caracteres;
- preferência por parágrafos, linhas, frases e palavras.

A sobreposição reduz a perda de contexto na fronteira entre dois chunks.

## 5. Embeddings

`EmbeddingService` usa `BAAI/bge-m3`. O modelo transforma texto e perguntas em
vetores normalizados de 1.024 dimensões.

Na ingestão, vários chunks são enviados ao modelo em lote. Isso reduz o custo
em comparação com uma chamada por trecho. O snapshot é carregado do cache
local para não depender da internet durante as consultas.

## 6. Busca semântica

`RetrieverService` gera o embedding da pergunta e chama
`search_similar_chunks`.

O pgvector usa distância cosseno com o operador `<=>`. A consulta seleciona o
melhor chunk de cada jurisprudência antes de ordenar por similaridade. Isso
evita que cinco trechos do mesmo processo dominem as fontes.

## 7. Geração da resposta

`GenerationService` monta um prompt com pergunta, trechos e metadados. O prompt
instrui o modelo a:

- usar somente as fontes recuperadas;
- responder em português claro;
- citar `[Fonte 1]`, `[Fonte 2]` etc.;
- declarar quando o contexto for insuficiente;
- não apresentar aconselhamento jurídico definitivo.

`GroqClient` envia o prompt ao modelo configurado. A chave vem de
`GROQ_API_KEY`.

## 8. Chat e interface

`ChatService` coordena recuperação e geração e retorna `ChatResponse`, composto
pela resposta e pelas fontes.

`app/app.py` apresenta o JurisIA no Streamlit. Cada fonte mostra processo,
tribunal, órgão, data, relator, relevância, trecho utilizado e link direto para
o TJDFT.

## 9. Operação

O fluxo para testar a aplicação é:

1. iniciar Docker;
2. restaurar o backup fornecido;
3. baixar o modelo BGE-M3;
4. iniciar o Streamlit.

Coleta de novos JSONs, aplicação do schema e ingestão são tarefas de manutenção
da base, não requisitos para quem apenas avalia o chatbot.

Logs do chatbot são gravados em `data/jurisia.log`. Dados brutos e backups
ficam sob `data/`. Apenas `data/backups/jurisiadb.dump` é versionado; JSONs,
logs e backups adicionais permanecem ignorados.
