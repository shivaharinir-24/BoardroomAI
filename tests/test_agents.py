
import unittest
from unittest.mock import Mock

from agents.base_agent import BaseExecutiveAgent
from agents.ceo_agent import CEOAgent
from agents.cfo_agent import CFOAgent
from agents.cto_agent import CTOAgent
from agents.cmo_agent import CMOAgent
from agents.coo_agent import COOAgent

from core.models import BusinessQuestion
from core.llm_service import LLMService, LLMServiceError


class TestExecutiveAgents(unittest.TestCase):

    def setUp(self):

        self.mock_llm = Mock(spec=LLMService)

        self.mock_llm.generate_response.return_value = (
            "Simulated executive business assessment."
        )

        self.question = BusinessQuestion(
            question="Should we invest in AI automation?",
            company_name="ABC Technologies",
            industry="Technology",
            budget=10000000
        )

        self.agents = [
            CFOAgent(self.mock_llm),
            CTOAgent(self.mock_llm),
            CMOAgent(self.mock_llm),
            COOAgent(self.mock_llm)
        ]

        self.ceo = CEOAgent(self.mock_llm)

    def test_agent_inheritance(self):

        for agent in self.agents + [self.ceo]:
            self.assertIsInstance(
                agent,
                BaseExecutiveAgent
            )

    def test_agent_profiles(self):

        for agent in self.agents + [self.ceo]:

            profile = agent.get_profile()

            self.assertEqual(
                profile["role"],
                agent.role.name
            )

            self.assertTrue(profile["responsibilities"])

    def test_agent_analysis(self):

        for agent in self.agents + [self.ceo]:

            result = agent.analyze(self.question)

            self.assertEqual(
                result["agent"],
                agent.role.name
            )

            self.assertEqual(
                result["question_id"],
                self.question.question_id
            )

            self.assertEqual(
                result["status"],
                "completed"
            )

            self.assertTrue(result["analysis"])

    def test_cfo_budget(self):

        result = self.agents[0].analyze(self.question)

        self.assertEqual(
            result["budget"],
            10000000
        )

    def test_llm_service_called(self):

        self.agents[0].analyze(self.question)

        self.mock_llm.generate_response.assert_called_once()

    def test_ceo_synthesis(self):

        analyses = [
            agent.analyze(self.question)
            for agent in self.agents
        ]

        result = self.ceo.synthesize(
            self.question,
            analyses
        )

        self.assertEqual(result["agent"], "CEO")
        self.assertEqual(result["departments_consulted"], 4)
        self.assertEqual(result["status"], "completed")
        self.assertTrue(result["recommendation"])

        self.assertEqual(
            self.mock_llm.generate_response.call_count,
            5
        )

    def test_incomplete_departmental_analyses(self):

        analyses = [
            agent.analyze(self.question)
            for agent in self.agents[:3]
        ]

        with self.assertRaises(ValueError):

            self.ceo.synthesize(
                self.question,
                analyses
            )

    def test_question_id_mismatch(self):

        analyses = [
            agent.analyze(self.question)
            for agent in self.agents
        ]

        analyses[0]["question_id"] = "invalid-id"

        with self.assertRaises(ValueError):

            self.ceo.synthesize(
                self.question,
                analyses
            )

    def test_incomplete_analysis_status(self):

        analyses = [
            agent.analyze(self.question)
            for agent in self.agents
        ]

        analyses[0]["status"] = "pending"

        with self.assertRaises(ValueError):

            self.ceo.synthesize(
                self.question,
                analyses
            )

    def test_llm_failure(self):

        self.mock_llm.generate_response.side_effect = (
            LLMServiceError("Simulated API failure")
        )

        with self.assertRaises(LLMServiceError):

            self.agents[0].analyze(self.question)

    def test_abstract_base_agent(self):

        with self.assertRaises(TypeError):

            BaseExecutiveAgent(
                name="Test Agent",
                role=self.agents[0].role,
                responsibilities=[]
            )


if __name__ == "__main__":
    unittest.main()
