from typing import Literal

BoardSectionKey = Literal["accounts", "credit", "debit", "ewallet", "investment", "loans", "savings"]

BOARD_SECTION_KEY_VALUES: set[BoardSectionKey] = {
    "accounts",
    "credit",
    "debit",
    "ewallet",
    "investment",
    "loans",
    "savings",
}


def check_board_section_key(value: str) -> BoardSectionKey:
    if value in BOARD_SECTION_KEY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {BOARD_SECTION_KEY_VALUES!r}")
