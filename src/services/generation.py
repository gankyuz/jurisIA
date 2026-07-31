from src.llm.groq_client import GroqClient


class GenerationService:
    def __init__(self, llm=None):
        self.llm = llm or GroqClient()

    def create_prompt(
        self,
        question: str,
        contexts: list,
    ) -> str:
        # Cada trecho recebe um identificador que o LLM pode citar na resposta.
        formatted_contexts = []

        for index, item in enumerate(contexts, start=1):
            if hasattr(item, "texto"):
                header = (
                    f"Fonte {index}: processo {item.numero_processo}, "
                    f"{item.tribunal}, {item.orgao_julgador}, "
                    f"julgado em {item.data_julgamento:%d/%m/%Y}"
                )
                texto = item.texto
            else:
                header = f"Fonte {index}"
                texto = item[2]

            formatted_contexts.append(f"{header}\n{texto}")

        context_text = "\n\n".join(formatted_contexts)

        return f"""
Você é o JurisIA, um assistente de pesquisa jurisprudencial.

Responda em português claro, inclusive para pessoas sem formação jurídica.
Use somente as fontes fornecidas abaixo.
Não invente leis, fatos, processos ou entendimentos.
Quando as fontes forem insuficientes, diga isso explicitamente.
Não apresente a resposta como aconselhamento jurídico definitivo.
Cite as fontes no texto usando [Fonte 1], [Fonte 2] e assim por diante.

FONTES
{context_text}

PERGUNTA
{question}

RESPOSTA
""".strip()

    def answer(
        self,
        question: str,
        contexts: list,
    ) -> str:
        prompt = self.create_prompt(question, contexts)
        return self.llm.generate(prompt)
