
import os

from dotenv import load_dotenv
from openai import OpenAI, OpenAIError


class LLMServiceError(Exception):
    """Raised when LLM response generation fails."""
    pass


class LLMService:

    def __init__(self):
        load_dotenv()

        api_key = os.getenv("OPENAI_API_KEY")
        self.model = os.getenv(
            "OPENAI_MODEL", "gpt-4.1-mini"
        )

        if not api_key:
            raise LLMServiceError(
                "OpenAI API key is missing."
            )

        self.client = OpenAI(
            api_key=api_key,
            timeout=60.0,
            max_retries=2
        )

    def generate_response(
        self,
        system_prompt: str,
        user_prompt: str,
        max_output_tokens: int = 1000
    ) -> str:

        try:
            response = self.client.responses.create(
                model=self.model,
                instructions=system_prompt,
                input=user_prompt,
                max_output_tokens=max_output_tokens,
                store=False
            )

        except OpenAIError as error:
            raise LLMServiceError(
                f"LLM request failed: {type(error).__name__}"
            ) from error

        if response.status != "completed":
            raise LLMServiceError(
                f"Response status: {response.status}"
            )

        if not response.output_text.strip():
            raise LLMServiceError(
                "The model returned an empty response."
            )

        return response.output_text
