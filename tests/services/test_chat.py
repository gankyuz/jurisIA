from src.services.chat import ChatService


class FakeRetriever:

    def retrieve(self, question):

        return [
            (
                1,
                1,
                "O tribunal reconheceu dano moral."
            )
        ]


class FakeGeneration:

    def answer(
        self,
        question,
        contexts
    ):

        return "Resposta jurídica simplificada"


def test_chat():

    service = ChatService(
        retriever=FakeRetriever(),
        generation=FakeGeneration()
    )


    response = service.ask(
        "Houve dano moral?"
    )


    assert response == (
        "Resposta jurídica simplificada"
    )