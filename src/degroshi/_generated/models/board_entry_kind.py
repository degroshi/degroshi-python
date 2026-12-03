from typing import Literal

BoardEntryKind = Literal["account", "folder"]

BOARD_ENTRY_KIND_VALUES: set[BoardEntryKind] = {
    "account",
    "folder",
}


def check_board_entry_kind(value: str) -> BoardEntryKind:
    if value in BOARD_ENTRY_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {BOARD_ENTRY_KIND_VALUES!r}")
