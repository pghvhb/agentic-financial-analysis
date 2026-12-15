from typing import Literal
from pydantic import BaseModel, ConfigDict

from langchain_core.messages import HumanMessage
from autonomous_agent import app, llm


class FinancialReport(BaseModel):

    model_config = ConfigDict(
        strict=True,
        extra="forbid",
        allow_inf_nan=False
    )

    company: str
    fiscal_year: int
    currency: Literal["CAD", "USD"] | None
    unit: Literal["units", "thousand", "million", "billion"] | None

    revenue: float | None
    net_income: float | None
    net_profit_margin: float | None

    source_pages: list[int]
    limitations: list[str]


def generate_report(question: str) -> FinancialReport:

    result = app.invoke(
        {"messages": [HumanMessage(content=question)]},
        config={"recursion_limit": 15}
    )

    answer = result["messages"][-1].content

    structured_llm = llm.with_structured_output(
        FinancialReport,
        method="json_schema"
    )

    report = structured_llm.invoke(
        "Convert the following financial answer into "
        "a structured report. "
        "Do not calculate, estimate or invent missing values. "
        "Use null for unavailable financial figures. "
        "Preserve the source page numbers.\n\n"
        f"{answer}"
    )

    return report


if __name__ == "__main__":

    question = (
        "Generate a financial report for RBC in 2025, "
        "including total revenue, net income, "
        "net profit margin, reported currency, financial units and source page numbers."
    )

    report = generate_report(question)

    print("\n--- Structured Financial Report ---")
    print(report.model_dump_json(indent=2))
