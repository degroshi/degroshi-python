from typing import Literal

BudgetResponseHealthType0 = Literal["almost", "ok", "over"]

BUDGET_RESPONSE_HEALTH_TYPE_0_VALUES: set[BudgetResponseHealthType0] = {
    "almost",
    "ok",
    "over",
}


def check_budget_response_health_type_0(value: str) -> BudgetResponseHealthType0:
    if value in BUDGET_RESPONSE_HEALTH_TYPE_0_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {BUDGET_RESPONSE_HEALTH_TYPE_0_VALUES!r}")
