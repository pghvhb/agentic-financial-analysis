import pytest
from pydantic import ValidationError

from src.tool_calling import (
    calculate_net_profit_margin,
    ProfitMarginArguments
)


def test_normal_profit_margin():
    result = calculate_net_profit_margin(500000, 75000)
    assert result == pytest.approx(15.0)


def test_negative_net_income():
    result = calculate_net_profit_margin(500000, -75000)
    assert result == pytest.approx(-15.0)


def test_zero_revenue():
    with pytest.raises(ValueError, match="Revenue cannot be zero"):
        calculate_net_profit_margin(0, 50000)


def test_missing_argument():
    with pytest.raises(ValidationError):
        ProfitMarginArguments.model_validate({
            "revenue": 500000
        })


def test_invalid_argument_type():
    with pytest.raises(ValidationError):
        ProfitMarginArguments.model_validate({
            "revenue": "500000",
            "net_income": 75000
        })


def test_unexpected_argument():
    with pytest.raises(ValidationError):
        ProfitMarginArguments.model_validate({
            "revenue": 500000,
            "net_income": 75000,
            "currency": "CAD"
        })