from datetime import date

from src.models.search_result import SearchResult
from src.services.chat import ChatService
from src.services.generation import GenerationService


class FakeLLM:
    def generate(self, prompt):
        return "Resposta fundamentada"


class FakeRetriever:
    def __init__(self, sources):
        self.sources = sources

    def retrieve(self, question):
        return self.sources


def make_source():
    return SearchResult(
        chunk_id=1,
        jurisprudencia_id=2,
        texto="O adicional por serviço extraordinário é devido.",
        similaridade=0.8,
        numero_processo="0700000-00.2026.8.07.0000",
        tribunal="TJDFT",
        orgao_julgador="1ª Turma Cível",
        relator="Relator",
        data_julgamento=date(2026, 1, 1),
        url="https://example.com",
    )


def test_prompt_inclui_identificacao_da_fonte():
    service = GenerationService(llm=FakeLLM())

    prompt = service.create_prompt("Há horas extras?", [make_source()])

    assert "JurisIA" in prompt
    assert "processo 0700000-00.2026.8.07.0000" in prompt
    assert "[Fonte 1]" in prompt


def test_chat_retorna_resposta_e_fontes():
    source = make_source()
    service = ChatService(
        retriever=FakeRetriever([source]),
        generation=GenerationService(llm=FakeLLM()),
    )

    response = service.ask_with_sources("Há horas extras?")

    assert response.answer == "Resposta fundamentada"
    assert response.sources == [source]
