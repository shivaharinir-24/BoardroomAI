
import unittest
from datetime import timezone

from core.models import BusinessQuestion


class TestBusinessQuestion(unittest.TestCase):

    def test_question_creation(self):
        question = BusinessQuestion(
            question="Should we invest in AI automation?"
        )

        self.assertEqual(
            question.question,
            "Should we invest in AI automation?"
        )

    def test_default_currency(self):
        question = BusinessQuestion(question="Business expansion")
        self.assertEqual(question.currency, "INR")

    def test_default_budget(self):
        question = BusinessQuestion(question="Business expansion")
        self.assertIsNone(question.budget)

    def test_unique_question_ids(self):
        question1 = BusinessQuestion(question="First question")
        question2 = BusinessQuestion(question="Second question")

        self.assertNotEqual(
            question1.question_id,
            question2.question_id
        )

    def test_timestamp_timezone(self):
        question = BusinessQuestion(question="Business expansion")

        self.assertEqual(
            question.created_at.tzinfo,
            timezone.utc
        )


if __name__ == "__main__":
    unittest.main()
