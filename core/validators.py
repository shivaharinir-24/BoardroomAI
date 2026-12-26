
import math

from core.models import BusinessQuestion
from core.exceptions import BusinessValidationError


def validate_business_question(
    business_question: BusinessQuestion
) -> None:

    question = business_question.question

    if not isinstance(question, str):
        raise BusinessValidationError(
            "Business question must be a string."
        )

    if not question.strip():
        raise BusinessValidationError(
            "Business question cannot be empty."
        )

    if len(question.strip()) < 10:
        raise BusinessValidationError(
            "Business question must contain at least 10 characters."
        )

    if len(question) > 5000:
        raise BusinessValidationError(
            "Business question cannot exceed 5000 characters."
        )

    budget = business_question.budget

    if budget is not None:

        if isinstance(budget, bool) or not isinstance(
            budget, (int, float)
        ):
            raise BusinessValidationError(
                "Budget must be a numeric value."
            )

        if not math.isfinite(budget):
            raise BusinessValidationError(
                "Budget must be a finite number."
            )

        if budget < 0:
            raise BusinessValidationError(
                "Budget cannot be negative."
            )

    currency = business_question.currency

    if not isinstance(currency, str):
        raise BusinessValidationError(
            "Currency must be a string."
        )

    if (
        len(currency) != 3
        or not currency.isascii()
        or not currency.isalpha()
        or not currency.isupper()
    ):
        raise BusinessValidationError(
            "Currency must be a three-letter uppercase code."
        )
