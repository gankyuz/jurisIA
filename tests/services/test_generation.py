from src.services.generation import GenerationService


class FakeLLM:

    def generate(self, prompt):
        return "resposta teste"


def test_create_prompt():

    service = GenerationService(
        llm=FakeLLM()
    )

    contexts = [
        (
            1,
            1,
            "O tribunal reconheceu dano moral."
        )
    ]

    prompt = service.create_prompt(
        "Houve dano moral?",
        contexts
    )

    assert "dano moral" in prompt