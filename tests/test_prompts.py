
import unittest

from agents.roles import ExecutiveRole

from config.prompts import (
    EXECUTIVE_PROMPTS,
    COMMON_EXECUTIVE_RULES,
    get_executive_prompt
)


class TestExecutivePrompts(unittest.TestCase):

    def test_all_executive_roles_registered(self):

        self.assertEqual(
            set(EXECUTIVE_PROMPTS.keys()),
            set(ExecutiveRole)
        )

    def test_prompts_are_not_empty(self):

        for role in ExecutiveRole:

            prompt = get_executive_prompt(role)

            self.assertTrue(prompt.strip())

    def test_common_rules_included(self):

        for role in ExecutiveRole:

            prompt = get_executive_prompt(role)

            self.assertIn(
                COMMON_EXECUTIVE_RULES,
                prompt
            )

    def test_unique_executive_prompts(self):

        prompts = list(EXECUTIVE_PROMPTS.values())

        self.assertEqual(
            len(prompts),
            len(set(prompts))
        )


if __name__ == "__main__":
    unittest.main()
