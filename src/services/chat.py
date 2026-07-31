from dataclasses import dataclass

from src.services.retriever import RetrieverService
from src.services.generation import GenerationService


@dataclass
class ChatResponse:
    answer: str
    sources: list


class ChatService:
    def __init__(
        self,
        retriever=None,
        generation=None
    ):

        self.retriever = (
            retriever 
            or RetrieverService()
        )

        self.generation = (
            generation
            or GenerationService()
        )


    def ask(
        self,
        question: str
    ) -> str:
        return self.ask_with_sources(question).answer

    def ask_with_sources(
        self,
        question: str,
    ) -> ChatResponse:

        # RAG: primeiro recupera evidências, depois redige com essas evidências.
        contexts = self.retriever.retrieve(
            question
        )

        answer = self.generation.answer(
            question,
            contexts
        )

        return ChatResponse(
            answer=answer,
            sources=contexts,
        )
