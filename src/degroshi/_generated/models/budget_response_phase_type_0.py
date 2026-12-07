from typing import Literal

BudgetResponsePhaseType0 = Literal["ended", "running", "upcoming"]

BUDGET_RESPONSE_PHASE_TYPE_0_VALUES: set[BudgetResponsePhaseType0] = {
    "ended",
    "running",
    "upcoming",
}


def check_budget_response_phase_type_0(value: str) -> BudgetResponsePhaseType0:
    if value in BUDGET_RESPONSE_PHASE_TYPE_0_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {BUDGET_RESPONSE_PHASE_TYPE_0_VALUES!r}")
