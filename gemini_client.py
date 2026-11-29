
import os
from google import genai


GEMINI_MODEL_NAME = "gemini-3.5-flash-lite"


class GeminiClient:

    def __init__(self):

        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise RuntimeError(
                "Missing GEMINI_API_KEY environment variable."
            )

        self.client = genai.Client(api_key=api_key)

    def generate(self, prompt):

        response = self.client.models.generate_content(
            model=GEMINI_MODEL_NAME,
            contents=prompt
        )

        if not response.text:
            raise RuntimeError("Gemini returned an empty response.")

        return response.text.strip()
