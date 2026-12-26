
from agents.base_agent import BaseExecutiveAgent
from agents.roles import ExecutiveRole
from core.models import BusinessQuestion


class CFOAgent(BaseExecutiveAgent):

    def __init__(self):
        super().__init__(
            name="Finance Agent",
            role=ExecutiveRole.CFO,
            responsibilities=[
                "Financial feasibility",
                "Budget analysis",
                "Return on investment",
                "Financial risk assessment"
            ]
        )

    def analyze(self, question: BusinessQuestion) -> dict:
        return {
            "agent": self.role.name,
            "question_id": question.question_id,
            "perspective": "Financial",
            "analysis": "Financial feasibility assessment required.",
            "budget": question.budget,
            "status": "pending"
        }
