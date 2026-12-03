from typing import Literal

BoardFolderSectionKey = Literal["accounts", "credit", "debit", "ewallet", "investment", "loans", "savings"]

BOARD_FOLDER_SECTION_KEY_VALUES: set[BoardFolderSectionKey] = {
    "accounts",
    "credit",
    "debit",
    "ewallet",
    "investment",
    "loans",
    "savings",
}


def check_board_folder_section_key(value: str) -> BoardFolderSectionKey:
    if value in BOARD_FOLDER_SECTION_KEY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {BOARD_FOLDER_SECTION_KEY_VALUES!r}")
