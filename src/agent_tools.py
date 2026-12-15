from langchain_core.tools import tool

from rag import answer_question
from tool_calling import (
    calculate_net_profit_margin,
    ProfitMarginArguments
)


@tool
def search_financial_report(question: str) -> str:
    """Answer questions using the RBC 2025 annual report
    and return supporting PDF page citations."""

    return answer_question(question)


@tool(args_schema=ProfitMarginArguments)
def profit_margin(revenue: float, net_income: float) -> float | str:
    """Calculate net profit margin as a percentage.
    Both amounts must use the same currency and unit."""

    try:
        return calculate_net_profit_margin(
            revenue=revenue,
            net_income=net_income
        )

    except ValueError as error:
        return f"Calculation error: {error}"


agent_tools = [
    search_financial_report,
    profit_margin
]


if __name__ == "__main__":

    for item in agent_tools:
        print(f"\nTool: {item.name}")
        print(f"Description: {item.description}")
        print(f"Arguments: {item.args}")

    print("\n--- Calculator Test ---")

    print(profit_margin.invoke({
        "revenue": 2500000,
        "net_income": 420000
    }))