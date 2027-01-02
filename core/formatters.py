
import json

from core.models import BusinessQuestion


def format_business_question(
    question: BusinessQuestion
) -> str:

    business_context = {
        "question": question.question,
        "company_name": question.company_name,
        "industry": question.industry,
        "context": question.context,
        "budget": question.budget,
        "currency": question.currency
    }

    return (
        "Analyze the following business information "
        "from your assigned executive perspective.\n\n"
        + json.dumps(
            business_context,
            indent=2,
            ensure_ascii=False
        )
    )
