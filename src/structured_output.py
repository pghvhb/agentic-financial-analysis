from pydantic import BaseModel, ConfigDict, ValidationError

class FinancialReport(BaseModel):

    model_config = ConfigDict(strict=True, extra="forbid")
    
    company_name: str
    fiscal_year: int
    currency: str | None
    revenue: float | None
    operating_expenses: float | None
    net_income: float | None

if __name__ == "__main__":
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
            print(error)
