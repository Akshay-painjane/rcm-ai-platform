import os
from groq import Groq
import os

groq_api_key = os.getenv("GROQ_API_KEY")

class GroqLLM:
    def __init__(self, model="llama-3.1-8b-instant"):
        self.client = Groq(api_key=GROQ_API_KEY)
        self.model = model

    def generate(self, query: str, docs: list[str]) -> str:
        context = "\n\n".join(docs)

        prompt = f"""
        You are a helpful assistant.
        Answer the question strictly using the provided context no new information.

        Context:
        {context}

        Question:
        {query}

        Answer:
        """

        # ---- CALL GROQ API HERE ----
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "user", "content": prompt}
            ],
            temperature=0
        )

        return response.choices[0].message.content