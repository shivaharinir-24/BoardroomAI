
from agents.ceo_agent import CEOAgent
from agents.cfo_agent import CFOAgent
from agents.cto_agent import CTOAgent
from agents.cmo_agent import CMOAgent
from agents.coo_agent import COOAgent
from core.models import BusinessQuestion
from core.validators import validate_business_question
from core.exceptions import BusinessValidationError


def main():
    print("Welcome to BoardroomAI")
    print("Every decision deserves a boardroom.")

    question = BusinessQuestion(
        question="Should we invest in AI automation?",
        company_name="ABC Technologies",
        industry="Information Technology",
        context="Reduce operational costs",
        budget=10000000
    )
    try:
        validate_business_question(question)
        print("\nBusiness question validated successfully.")

    except BusinessValidationError as error:
        print(f"\nValidation Error: {error}")
        return

    
    agents = [
        CFOAgent(),
        CTOAgent(),
        CMOAgent(),
        COOAgent()
    ]

    ceo = CEOAgent()
    analyses = []

    print("\nBusiness Question:", question.question)
    print("\nExecutive Boardroom Session")
    print("-" * 50)

    for agent in agents:
        result = agent.analyze(question)
        analyses.append(result)

        print(f"\nAgent: {result['agent']}")
        print(f"Perspective: {result['perspective']}")
        print(f"Analysis: {result['analysis']}")
        print(f"Status: {result['status']}")

    final_report = ceo.synthesize(analyses)

    print("\nCEO Recommendation")
    print("-" * 50)
    print(final_report["recommendation"])
    print("Departments consulted:", len(analyses))


if __name__ == "__main__":
    main()
