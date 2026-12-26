
from abc import ABC, abstractmethod

from agents.roles import ExecutiveRole
from core.models import BusinessQuestion


class BaseExecutiveAgent(ABC):

    def __init__(
        self,
        name: str,
        role: ExecutiveRole,
        responsibilities: list[str]
    ):
        self.name = name
        self.role = role
        self.responsibilities = responsibilities.copy()

    def get_profile(self) -> dict:
        return {
            "name": self.name,
            "role": self.role.name,
            "designation": self.role.value,
            "responsibilities": self.responsibilities.copy()
        }

    @abstractmethod
    def analyze(self, question: BusinessQuestion) -> dict:
        pass
