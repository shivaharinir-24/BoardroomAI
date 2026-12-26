
from dataclasses import dataclass, field
from datetime import datetime, timezone
from uuid import uuid4


@dataclass
class BusinessQuestion:
    question: str
    company_name: str = "Not specified"
    industry: str = "Not specified"
    context: str = ""
    budget: float | None = None
    currency: str = "INR"

    question_id: str = field(
        default_factory=lambda: str(uuid4())
    )

    created_at: datetime = field(
        default_factory=lambda: datetime.now(timezone.utc)
    )
