import os

from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel, ValidationError, ConfigDict, Field


class FinancialReport(BaseModel):

    model_config = ConfigDict(
        strict=True,
        extra="forbid",
        allow_inf_nan=False
    )

    company_name: str | None = Field(
        min_length=1,
        description="Company name explicitly stated in the document."
    )

    fiscal_year: int | None = Field(
        ge=1900,
        le=2100,
        description="Fiscal year explicitly stated in the document."
    )

    currency: str | None = Field(
        pattern=r"^[A-Z]{3}$",
        description="Explicitly identified three-letter currency code."
    )

    revenue: float | None
    operating_expenses: float | None
    net_income: float | None

# 2. Load API configuration

load_dotenv()

api_key = os.getenv("LLM_API_KEY")
base_url = os.getenv("LLM_BASE_URL")
model = os.getenv("LLM_MODEL")

if not all([api_key, base_url, model]):
    raise ValueError("Missing LLM configuration.")


# 3. Initialize the API client

client = OpenAI(
    api_key=api_key,
    base_url=base_url
)


# 4. Define the source document

financial_text = """
The company reported total revenue of USD 2,500,000,
operating expenses of USD 1,800,000,
and net income of USD 420,000.
"""

# financial_text = """
# ABC Corporation reported its financial results
# for the fiscal year 2025.

# Total revenue was $2,500,000,
# operating expenses were $1,800,000,
# and net income was $420,000.
# """

# # financial_text = """
# # ABC Corporation published its financial results
# # for the fiscal year 2025.

# # The company reported total revenue of USD 2,500,000
# # and operating expenses of USD 1,800,000.
# # """

# # # financial_text = """
# # # ABC Corporation published its financial results
# # # for the fiscal year 2025.

# # # The company reported total revenue of USD 2,500,000,
# # # operating expenses of USD 1,800,000,
# # # and net income of USD 420,000.
# # # """


# 5. Request structured output from the LLM

response = client.chat.completions.create(
    model=model,
    messages=[
        {
            "role": "system",
            "content": (
            "You are a financial information extraction system. "
            "Extract only information explicitly stated "
            "in the source document. "
            "Return null for any missing or ambiguous field. "
            "Never substitute empty strings, zero, or placeholder "
            "values for missing information. "
            "Preserve explicitly stated currency codes, "
            "such as USD, CAD, or EUR. "
            "Do not infer currency from ambiguous symbols. "
            "Do not calculate or estimate unreported financial values. "
            "Return monetary amounts as numbers without "
            "currency symbols or thousands separators."
        )
        },
        {
            "role": "user",
            "content": financial_text
        }
    ],
    temperature=0.2,
    max_completion_tokens=2048,
    response_format={
        "type": "json_schema",
        "json_schema": {
            "name": "financial_report",
            "strict": True,
            "schema": FinancialReport.model_json_schema()
        }
    }
)


# 6. Retrieve the generated JSON

choice = response.choices[0]

if choice.finish_reason != "stop":
    raise RuntimeError(
        f"Incomplete response: {choice.finish_reason}"
    )

raw_output = choice.message.content

if not raw_output:
    raise ValueError("The LLM returned no content.")

print("\n--- Raw LLM Output ---")
print(raw_output)


# 7. Validate the LLM output

try:
    report = FinancialReport.model_validate_json(
        raw_output
    )

    print("\n--- Validation Successful ---")
    print(report.model_dump_json(indent=2))

    print("\n--- Python Data Types ---")
    print(f"Revenue: {type(report.revenue).__name__}")
    print(f"Fiscal year: {type(report.fiscal_year).__name__}")

except ValidationError as error:
    print("\n--- Validation Failed ---")
    print(error)


# # 8. Display token usage

# print("\n--- Token Usage ---")

# if response.usage:
#     print(response.usage.model_dump_json(indent=2))
