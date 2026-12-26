
import unittest

from core.models import BusinessQuestion
from core.validators import validate_business_question
from core.exceptions import BusinessValidationError


class TestBusinessValidation(unittest.TestCase):

    def test_valid_question(self):
        question = BusinessQuestion(
            question="Should we expand our business?",
            budget=1000000
        )

        self.assertIsNone(
            validate_business_question(question)
        )

    def test_empty_question(self):
        with self.assertRaises(BusinessValidationError):
            validate_business_question(
                BusinessQuestion(question="")
            )

    def test_short_question(self):
        with self.assertRaises(BusinessValidationError):
            validate_business_question(
                BusinessQuestion(question="AI?")
            )

    def test_negative_budget(self):
        with self.assertRaises(BusinessValidationError):
            validate_business_question(
                BusinessQuestion(
                    question="Should we expand our business?",
                    budget=-1000
                )
            )

    def test_invalid_currency(self):
        with self.assertRaises(BusinessValidationError):
            validate_business_question(
                BusinessQuestion(
                    question="Should we expand our business?",
                    currency="123"
                )
            )

    def test_unspecified_budget(self):
        question = BusinessQuestion(
            question="Should we launch a new product?"
        )

        self.assertIsNone(
            validate_business_question(question)
        )

    def test_invalid_budget_type(self):
        with self.assertRaises(BusinessValidationError):
            validate_business_question(
                BusinessQuestion(
                    question="Should we invest in technology?",
                    budget="invalid"
                )
            )

    def test_infinite_budget(self):
        with self.assertRaises(BusinessValidationError):
            validate_business_question(
                BusinessQuestion(
                    question="Should we invest in technology?",
                    budget=float("inf")
                )
            )


if __name__ == "__main__":
    unittest.main()
