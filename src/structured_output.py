from pydantic import BaseModel, ConfigDict, Field

class FinancialReport(BaseModel):

    model_config = ConfigDict(strict=True,extra="forbid")
    
    company_name: str
    fiscal_year: int
    currency: str | None
    # revenue: float | None = Field(strict=True)
    revenue: float | None
    operating_expenses: float | None
    net_income: float | None

# report = FinancialReport(
#     company_name="ABC Corporation",
#     fiscal_year=2025,
#     currency="USD",
#     revenue=2500000,
#     operating_expenses=1800000,
#     net_income=420000
# )

# print(report)
# print("\n--- JSON Output ---")
# print(report.model_dump_json(indent=2))

# print("\n--- JSON Schema ---")
# print(FinancialReport.model_json_schema())

from pydantic import ValidationError

test_cases = [
    ("Valid number", 2500000),
    ("Numeric string", "2500000"),
    ("Missing value", None),
    ("Invalid string", "unknown"),
    ("Formatted currency", "$2,500,000"),
    ("Boolean", True),
    ("Floating-point number", 2500000.0)
]

for label, value in test_cases:
    print(f"\n--- {label} ---")

    try:
        report = FinancialReport(
            company_name="ABC Corporation",
            fiscal_year=2025,
            currency="USD",
            revenue=value,
            operating_expenses=1800000,
            net_income=420000
        )

        print("Validation successful")
        print(f"Revenue: {report.revenue}")
        print(f"Data type: {type(report.revenue).__name__}")

    except ValidationError as error:
        print("Validation failed")
        # print(value)
        print(error)




# from pydantic import BaseModel, ValidationError


# class FinancialReport(BaseModel):
#     company_name: str
#     fiscal_year: int
#     currency: str | None
#     revenue: float | None
#     operating_expenses: float | None
#     net_income: float | None


# data = {
#     "company_name": "ABC Corporation",
#     "fiscal_year": 2025,
#     "currency": "USD",
#     "revenue": "2500000",
#     "operating_expenses": 1800000,
#     "net_income": 420000
# }


# # Lax validation
# print("\n--- Lax Validation ---")

# try:
#     report = FinancialReport.model_validate(
#         data,
#         strict=False
#     )

#     print(report)
#     print(type(report.revenue))

# except ValidationError as error:
#     print(error)


# # Strict validation
# print("\n--- Strict Validation ---")

# try:
#     report = FinancialReport.model_validate(
#         data,
#         strict=True
#     )

#     print(report)
#     print(type(report.revenue))

# except ValidationError as error:
#     print(error)
    
    

# from pydantic import BaseModel, ConfigDict, Field

# class FinancialReport(BaseModel):

#     # model_config = ConfigDict(strict=True)

#     company_name: str
#     fiscal_year: int
#     currency: str | None
#     # revenue: float | None = Field(strict=True)
#     revenue: float | None
#     operating_expenses: float | None
#     net_income: float | None

# # report = FinancialReport(
# #     company_name="ABC Corporation",
# #     fiscal_year=2025,
# #     currency="USD",
# #     revenue=2500000,
# #     operating_expenses=1800000,
# #     net_income=420000
# # )

# # print(report)
# # print("\n--- JSON Output ---")
# # print(report.model_dump_json(indent=2))

# # print("\n--- JSON Schema ---")
# # print(FinancialReport.model_json_schema())

# from pydantic import ValidationError

# test_cases = [
#     ("Valid number", 2500000),
#     ("Numeric string", "2500000"),
#     ("Missing value", None),
#     ("Invalid string", "unknown"),
#     ("Formatted currency", "$2,500,000")
# ]

# for label, value in test_cases:
#     print(f"\n--- {label} ---")

#     try:
#         report = FinancialReport(
#             company_name="ABC Corporation",
#             fiscal_year=2025,
#             currency="USD",
#             revenue=value,
#             operating_expenses=1800000,
#             net_income=420000
#         )

#         print("Validation successful")
#         print(f"Revenue: {report.revenue}")
#         print(f"Data type: {type(report.revenue).__name__}")

#     except ValidationError as error:
#         print("Validation failed")
#         # print(error)
