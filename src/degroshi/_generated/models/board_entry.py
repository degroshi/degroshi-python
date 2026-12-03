from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.board_entry_kind import BoardEntryKind
from ..models.board_entry_kind import check_board_entry_kind
from ..types import UNSET, Unset
from typing import cast


T = TypeVar("T", bound="BoardEntry")


@_attrs_define
class BoardEntry:
    """
    Attributes:
        kind (BoardEntryKind):
        account_id (None | str | Unset):
        folder_key (None | str | Unset):
    """

    kind: BoardEntryKind
    account_id: None | str | Unset = UNSET
    folder_key: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind: str = self.kind

        account_id: None | str | Unset
        if isinstance(self.account_id, Unset):
            account_id = UNSET
        else:
            account_id = self.account_id

        folder_key: None | str | Unset
        if isinstance(self.folder_key, Unset):
            folder_key = UNSET
        else:
            folder_key = self.folder_key

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "kind": kind,
            }
        )
        if account_id is not UNSET:
            field_dict["account_id"] = account_id
        if folder_key is not UNSET:
            field_dict["folder_key"] = folder_key

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = check_board_entry_kind(d.pop("kind"))

        def _parse_account_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        account_id = _parse_account_id(d.pop("account_id", UNSET))

        def _parse_folder_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        folder_key = _parse_folder_key(d.pop("folder_key", UNSET))

        board_entry = cls(
            kind=kind,
            account_id=account_id,
            folder_key=folder_key,
        )

        board_entry.additional_properties = d
        return board_entry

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
