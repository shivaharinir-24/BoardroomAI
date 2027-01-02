
import unittest
from unittest.mock import patch, Mock

from openai import OpenAIError
from core.llm_service import LLMService, LLMServiceError


class TestLLMService(unittest.TestCase):

    def setUp(self):

        self.env_patcher = patch.dict(
            "os.environ",
            {
                "OPENAI_API_KEY": "test-api-key",
                "OPENAI_MODEL": "gpt-4.1-mini"
            }
        )

        self.env_patcher.start()
        self.addCleanup(self.env_patcher.stop)

        self.dotenv_patcher = patch(
            "core.llm_service.load_dotenv"
        )

        self.dotenv_patcher.start()
        self.addCleanup(self.dotenv_patcher.stop)

        self.client_patcher = patch(
            "core.llm_service.OpenAI"
        )

        self.mock_openai = self.client_patcher.start()
        self.addCleanup(self.client_patcher.stop)

        self.service = LLMService()

        self.mock_client = self.mock_openai.return_value

    def test_successful_response(self):

        response = Mock()

        response.status = "completed"
        response.output_text = "Business assessment"

        self.mock_client.responses.create.return_value = (
            response
        )

        result = self.service.generate_response(
            system_prompt="You are a business advisor.",
            user_prompt="Evaluate AI investment."
        )

        self.assertEqual(result, "Business assessment")

    def test_empty_response(self):

        response = Mock()

        response.status = "completed"
        response.output_text = ""

        self.mock_client.responses.create.return_value = (
            response
        )

        with self.assertRaises(LLMServiceError):

            self.service.generate_response(
                "System prompt",
                "User prompt"
            )

    def test_incomplete_response(self):

        response = Mock()

        response.status = "incomplete"
        response.output_text = "Partial response"

        self.mock_client.responses.create.return_value = (
            response
        )

        with self.assertRaises(LLMServiceError):

            self.service.generate_response(
                "System prompt",
                "User prompt"
            )

    def test_api_failure(self):

        self.mock_client.responses.create.side_effect = (
            OpenAIError("Simulated API error")
        )

        with self.assertRaises(LLMServiceError):

            self.service.generate_response(
                "System prompt",
                "User prompt"
            )

    def test_missing_api_key(self):

        with patch.dict(
            "os.environ",
            {"OPENAI_API_KEY": ""}
        ):

            with self.assertRaises(LLMServiceError):
                LLMService()


if __name__ == "__main__":
    unittest.main()
