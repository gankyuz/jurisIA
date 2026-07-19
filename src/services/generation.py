from src.llm.groq_client import GroqClient


class GenerationService:

    def __init__(self, llm=None):

        self.llm = llm or GroqClient()


    def create_prompt(
        self,
        question: str,
        contexts: list
    ) -> str:

        context_text = "\n\n".join(
            [
                item[2]
                for item in contexts
            ]
        )


        return f"""
            Você é um assistente jurídico educativo.

            Sua função é explicar decisões judiciais
            para pessoas sem formação em Direito.

            Use apenas o contexto fornecido.

            Se a informação não estiver no contexto,
            diga que não encontrou informação suficiente.

            Não invente leis, artigos ou decisões.

            Contexto:

            {context_text}


            Pergunta:

            {question}


            Explique de forma simples:
        """


    def answer(
        self,
        question: str,
        contexts: list
    ) -> str:

        prompt = self.create_prompt(
            question,
            contexts
        )

        return self.llm.generate(prompt)