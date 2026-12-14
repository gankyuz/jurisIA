from groq import Groq
import os

DEFAULT_GROQ_MODEL = "openai/gpt-oss-120b"


class GroqClient:

    def __init__(self):

        self.model = os.getenv("GROQ_MODEL") or DEFAULT_GROQ_MODEL

        self.client = Groq(
            api_key=os.getenv("GROQ_API_KEY")
        )


    def generate(
        self,
        prompt: str
    ) -> str:

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.2
        )

        return response.choices[0].message.content