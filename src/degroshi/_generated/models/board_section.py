from __future__ import annotations

from decimal import Decimal
from ..._decimal import decimal_in, decimal_out

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.board_section_key import BoardSectionKey
from ..models.board_section_key import check_board_section_key
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
    from ..models.board_entry import BoardEntry


T = TypeVar("T", bound="BoardSection")


@_attrs_define
class BoardSection:
    """
    Attributes:
        is_approximate (bool): A counted account is in another currency, so the total reads «≈».
        is_partial (bool): A counted account has no rate into base_currency and is left out of total.
        key (BoardSectionKey):
        entries (list[BoardEntry] | None | Unset):
        total (None | Decimal | Unset): Total adds what the section shows that net worth counts (each account's counted
            amount, its part on a pooled account), in base_currency; null when nothing in it counts.
    """

    is_approximate: bool
    is_partial: bool
    key: BoardSectionKey
    entries: list[BoardEntry] | None | Unset = UNSET
    total: None | Decimal | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.board_entry import BoardEntry  # noqa: PLC0415

        is_approximate = self.is_approximate

        is_partial = self.is_partial

        key: str = self.key

        entries: list[dict[str, Any]] | None | Unset
        if isinstance(self.entries, Unset):
            entries = UNSET
        elif isinstance(self.entries, list):
            entries = []
            for entries_type_0_item_data in self.entries:
                entries_type_0_item = entries_type_0_item_data.to_dict()
                entries.append(entries_type_0_item)

        else:
            entries = self.entries

        total: None | Decimal | Unset
        if isinstance(self.total, Unset):
            total = UNSET
        else:
            total = decimal_out(self.total)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "is_approximate": is_approximate,
                "is_partial": is_partial,
                "key": key,
            }
        )
        if entries is not UNSET:
            field_dict["entries"] = entries
        if total is not UNSET:
            field_dict["total"] = total

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.board_entry import BoardEntry  # noqa: PLC0415

        d = dict(src_dict)
        is_approximate = d.pop("is_approximate")

        is_partial = d.pop("is_partial")

        key = check_board_section_key(d.pop("key"))

        def _parse_entries(data: object) -> list[BoardEntry] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                entries_type_0 = []
                _entries_type_0 = data
                for entries_type_0_item_data in _entries_type_0:
                    entries_type_0_item = BoardEntry.from_dict(entries_type_0_item_data)

                    entries_type_0.append(entries_type_0_item)

                return entries_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[BoardEntry] | None | Unset, data)

        entries = _parse_entries(d.pop("entries", UNSET))

        def _parse_total(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        total = decimal_in(_parse_total(d.pop("total", UNSET)))

        board_section = cls(
            is_approximate=is_approximate,
            is_partial=is_partial,
            key=key,
            entries=entries,
            total=total,
        )

        board_section.additional_properties = d
        return board_section

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
