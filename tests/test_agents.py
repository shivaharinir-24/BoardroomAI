
import unittest

from agents.base_agent import BaseExecutiveAgent
from agents.roles import ExecutiveRole
from agents.ceo_agent import CEOAgent
from agents.cfo_agent import CFOAgent
from agents.cto_agent import CTOAgent
from agents.cmo_agent import CMOAgent
from agents.coo_agent import COOAgent
from core.models import BusinessQuestion


class TestExecutiveAgents(unittest.TestCase):

    def setUp(self):
        self.question = BusinessQuestion(
            question="Should we invest in AI automation?",
            budget=1000000
        )

        self.agents = [
            CEOAgent(),
            CFOAgent(),
            CTOAgent(),
            CMOAgent(),
            COOAgent()
        ]

    def test_agent_inheritance(self):
        for agent in self.agents:
            with self.subTest(agent=agent.role.name):
                self.assertIsInstance(
                    agent, BaseExecutiveAgent
                )

    def test_agent_profiles(self):
        for agent in self.agents:
            with self.subTest(agent=agent.role.name):
                profile = agent.get_profile()

                self.assertIn("name", profile)
                self.assertIn("role", profile)
                self.assertIn("responsibilities", profile)

    def test_agent_analysis(self):
        for agent in self.agents:
            with self.subTest(agent=agent.role.name):
                result = agent.analyze(self.question)

                self.assertIsInstance(result, dict)
                self.assertEqual(
                    result["agent"], agent.role.name
                )
                self.assertEqual(
                    result["question_id"],
                    self.question.question_id
                )

    def test_cfo_budget(self):
        result = CFOAgent().analyze(self.question)

        self.assertEqual(result["budget"], 1000000)

    def test_ceo_synthesis(self):
        analyses = [
            agent.analyze(self.question)
            for agent in self.agents
            if agent.role != ExecutiveRole.CEO
        ]

        result = CEOAgent().synthesize(analyses)

        self.assertEqual(result["agent"], "CEO")
        self.assertEqual(
            len(result["departmental_analyses"]), 4
        )

    def test_abstract_class(self):
        with self.assertRaises(TypeError):
            BaseExecutiveAgent(
                name="Test Agent",
                role=ExecutiveRole.CFO,
                responsibilities=[]
            )


if __name__ == "__main__":
    unittest.main()
