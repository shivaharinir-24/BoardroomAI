
from agents.ceo_agent import CEOAgent
from agents.cfo_agent import CFOAgent
from agents.cto_agent import CTOAgent
from agents.cmo_agent import CMOAgent
from agents.coo_agent import COOAgent

from core.models import BusinessQuestion
from core.llm_service import LLMService, LLMServiceError
from core.validators import validate_business_question
from core.exceptions import BusinessValidationError


def main():

    print("=" * 60)
    print("BOARDROOMAI")
    print("Every decision deserves a boardroom.")
    print("=" * 60)

    question = BusinessQuestion(
        question=(
            "Should our company invest in an AI-powered "
            "healthcare appointment management platform?"
        ),
        company_name="HealthTech Innovations",
        industry="Healthcare Technology",
        context=(
            "The company aims to reduce patient waiting "
            "times, improve hospital resource utilization "
            "and automate appointment scheduling."
        ),
        budget=10000000,
        currency="INR"
    )

    try:

        validate_business_question(question)

        print("\nBusiness Question:")
        print(question.question)

        print("\nCompany:", question.company_name)
        print("Industry:", question.industry)
        print(f"Budget: {question.currency} {question.budget:,.2f}")

        llm = LLMService()

        agents = [
            CFOAgent(llm),
            CTOAgent(llm),
            CMOAgent(llm),
            COOAgent(llm)
        ]

        ceo = CEOAgent(llm)

        analyses = []

        for agent in agents:

            print("\n" + "=" * 60)
            print(f"{agent.role.name} ANALYSIS")
            print("=" * 60)

            result = agent.analyze(question)

            analyses.append(result)

            print(result["analysis"])
            print("\nStatus:", result["status"])

        print("\n" + "=" * 60)
        print("CEO STRATEGIC RECOMMENDATION")
        print("=" * 60)

        final_report = ceo.synthesize(
            question,
            analyses
        )

        print(final_report["recommendation"])

        print("\n" + "=" * 60)
        print("BOARDROOM SESSION SUMMARY")
        print("=" * 60)

        print("Question ID:", final_report["question_id"])
        print(
            "Departments consulted:",
            final_report["departments_consulted"]
        )
        print("Status:", final_report["status"])

        print("\nBoardroom session completed successfully.")

    except (
        LLMServiceError,
        BusinessValidationError,
        ValueError
    ) as error:

        print(f"\nError: {error}")
        raise SystemExit(1)


if __name__ == "__main__":
    main()
