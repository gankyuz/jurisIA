from src.services.retriever import RetrieverService
from src.services.generation import GenerationService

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

        contexts = self.retriever.retrieve(
            question
        )

        answer = self.generation.answer(
            question,
            contexts
        )

        return answer