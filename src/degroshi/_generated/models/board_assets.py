from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
    from ..models.board_asset_other import BoardAssetOther
    from ..models.board_asset_part import BoardAssetPart


T = TypeVar("T", bound="BoardAssets")


@_attrs_define
class BoardAssets:
    """
    Attributes:
        account_count (int): How many accounts have money on them, the folded ones included (the card's link to all of
            them).
        excluded_count (int): The open accounts net worth leaves out (their count-in-net-worth switch is off).
        is_partial (bool): `is_partial` says an account net worth counts had no rate: it is left out of the rows
            (missing_rates names its currency).
        other (BoardAssetOther | None | Unset): Other folds the smallest accounts past the first five; null with six or
            fewer.
        parts (list[BoardAssetPart] | None | Unset): The open accounts net worth counts above zero, the largest first
            (the accounts list's order on a tie): all of them up to six, else the five largest, with Other folding the rest.
    """

    account_count: int
    excluded_count: int
    is_partial: bool
    other: BoardAssetOther | None | Unset = UNSET
    parts: list[BoardAssetPart] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.board_asset_other import BoardAssetOther  # noqa: PLC0415
        from ..models.board_asset_part import BoardAssetPart  # noqa: PLC0415

        account_count = self.account_count

        excluded_count = self.excluded_count

        is_partial = self.is_partial

        other: dict[str, Any] | None | Unset
        if isinstance(self.other, Unset):
            other = UNSET
        elif isinstance(self.other, BoardAssetOther):
            other = self.other.to_dict()
        else:
            other = self.other

        parts: list[dict[str, Any]] | None | Unset
        if isinstance(self.parts, Unset):
            parts = UNSET
        elif isinstance(self.parts, list):
            parts = []
            for parts_type_0_item_data in self.parts:
                parts_type_0_item = parts_type_0_item_data.to_dict()
                parts.append(parts_type_0_item)

        else:
            parts = self.parts

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "account_count": account_count,
                "excluded_count": excluded_count,
                "is_partial": is_partial,
            }
        )
        if other is not UNSET:
            field_dict["other"] = other
        if parts is not UNSET:
            field_dict["parts"] = parts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.board_asset_other import BoardAssetOther  # noqa: PLC0415
        from ..models.board_asset_part import BoardAssetPart  # noqa: PLC0415

        d = dict(src_dict)
        account_count = d.pop("account_count")

        excluded_count = d.pop("excluded_count")

        is_partial = d.pop("is_partial")

        def _parse_other(data: object) -> BoardAssetOther | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                other_type_0 = BoardAssetOther.from_dict(data)

                return other_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BoardAssetOther | None | Unset, data)

        other = _parse_other(d.pop("other", UNSET))

        def _parse_parts(data: object) -> list[BoardAssetPart] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                parts_type_0 = []
                _parts_type_0 = data
                for parts_type_0_item_data in _parts_type_0:
                    parts_type_0_item = BoardAssetPart.from_dict(parts_type_0_item_data)

                    parts_type_0.append(parts_type_0_item)

                return parts_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[BoardAssetPart] | None | Unset, data)

        parts = _parse_parts(d.pop("parts", UNSET))

        board_assets = cls(
            account_count=account_count,
            excluded_count=excluded_count,
            is_partial=is_partial,
            other=other,
            parts=parts,
        )

        board_assets.additional_properties = d
        return board_assets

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
