
from agents.base_agent import BaseExecutiveAgent
from agents.roles import ExecutiveRole
from core.models import BusinessQuestion
from core.llm_service import LLMService
from core.formatters import format_business_question
from config.prompts import get_executive_prompt


class CFOAgent(BaseExecutiveAgent):

    def __init__(self, llm_service=None):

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

        self.llm_service = llm_service

    def analyze(self, question: BusinessQuestion) -> dict:

        if self.llm_service is None:
            self.llm_service = LLMService()

        system_prompt = get_executive_prompt(self.role)

        user_prompt = format_business_question(question)

        analysis = self.llm_service.generate_response(
            system_prompt=system_prompt,
            user_prompt=user_prompt,
            max_output_tokens=1500
        )

        return {
            "agent": self.role.name,
            "question_id": question.question_id,
            "perspective": "Financial",
            "analysis": analysis,
            "budget": question.budget,
            "status": "completed"
        }
