import pytest
from pydantic import ValidationError
from jobpilot.settings import Settings, _clean


def test_clean_trims_lowercases_dedupes_and_keeps_order():
    assert _clean(["  Backend   Engineer", "backend engineer", "", "IBM", "Zeta"]) \
        == ["backend engineer", "ibm", "zeta"]


def test_defaults_are_valid():
    s = Settings()
    assert s.display_currency == "INR"
    assert s.min_salary is None


@pytest.mark.parametrize("bad", [
    {"min_score": 150},
    {"timezone": "Asia/Kolkatta"},
    {"timezone": ""},
    {"min_scroe": 80},
    {"experience_years": (5, 2)},
    {"experience_years": (-1, 3)},
    {"display_currency": "inr"},
    {"display_currency": "ABC"},
    {"min_salary": {"amount": 0, "currency": "INR"}},
    {"hours_per_year": 500},
    {"email_to": "nope"},
])
def test_invalid_values_raise(bad):
    with pytest.raises(ValidationError):
        Settings(**bad)


def test_json_round_trip():
    s = Settings(min_salary={"amount": 80000, "currency": "USD"}, run_time="07:30")
    assert Settings.model_validate_json(s.model_dump_json()) == s