from __future__ import annotations

from decimal import Decimal
from ..._decimal import decimal_in, decimal_out

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.board_folder_section_key import BoardFolderSectionKey
from ..models.board_folder_section_key import check_board_folder_section_key
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
    from ..models.folder_credit import FolderCredit


T = TypeVar("T", bound="BoardFolder")


@_attrs_define
class BoardFolder:
    """
    Attributes:
        is_balance_total_partial (bool):
        is_partial (bool):
        key (str): The brand's site («monobank.ua»), the provider code, or `own:<id>` for an own folder.
        name (str):
        own_balance (Decimal): `own_balance` adds the positive balances net worth counts (the tile's own money).
        section_key (BoardFolderSectionKey): The section the folder sits in: the one holding most of its accounts.
        account_ids (list[str] | None | Unset):
        balance_total (None | Decimal | Unset): `balance_total` adds every balance with its sign, in net worth or not (the
            sum beside the count when there is credit); null when none has a rate.
        credit (FolderCredit | None | Unset): Credit adds the credit accounts' debt, what can still be spent and the
            limits, every credit account in net worth or not; absent without one, or when one has no rate.
        own_folder_id (None | str | Unset): The own folder behind it; absent for an automatic one.
        total (None | Decimal | Unset): Total adds the counted amounts of its accounts net worth counts (the folder page);
            null when none has a rate.
    """

    is_balance_total_partial: bool
    is_partial: bool
    key: str
    name: str
    own_balance: Decimal
    section_key: BoardFolderSectionKey
    account_ids: list[str] | None | Unset = UNSET
    balance_total: None | Decimal | Unset = UNSET
    credit: FolderCredit | None | Unset = UNSET
    own_folder_id: None | str | Unset = UNSET
    total: None | Decimal | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.folder_credit import FolderCredit  # noqa: PLC0415

        is_balance_total_partial = self.is_balance_total_partial

        is_partial = self.is_partial

        key = self.key

        name = self.name

        own_balance = decimal_out(self.own_balance)

        section_key: str = self.section_key

        account_ids: list[str] | None | Unset
        if isinstance(self.account_ids, Unset):
            account_ids = UNSET
        elif isinstance(self.account_ids, list):
            account_ids = self.account_ids

        else:
            account_ids = self.account_ids

        balance_total: None | Decimal | Unset
        if isinstance(self.balance_total, Unset):
            balance_total = UNSET
        else:
            balance_total = decimal_out(self.balance_total)

        credit: dict[str, Any] | None | Unset
        if isinstance(self.credit, Unset):
            credit = UNSET
        elif isinstance(self.credit, FolderCredit):
            credit = self.credit.to_dict()
        else:
            credit = self.credit

        own_folder_id: None | str | Unset
        if isinstance(self.own_folder_id, Unset):
            own_folder_id = UNSET
        else:
            own_folder_id = self.own_folder_id

        total: None | Decimal | Unset
        if isinstance(self.total, Unset):
            total = UNSET
        else:
            total = decimal_out(self.total)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "is_balance_total_partial": is_balance_total_partial,
                "is_partial": is_partial,
                "key": key,
                "name": name,
                "own_balance": own_balance,
                "section_key": section_key,
            }
        )
        if account_ids is not UNSET:
            field_dict["account_ids"] = account_ids
        if balance_total is not UNSET:
            field_dict["balance_total"] = balance_total
        if credit is not UNSET:
            field_dict["credit"] = credit
        if own_folder_id is not UNSET:
            field_dict["own_folder_id"] = own_folder_id
        if total is not UNSET:
            field_dict["total"] = total

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.folder_credit import FolderCredit  # noqa: PLC0415

        d = dict(src_dict)
        is_balance_total_partial = d.pop("is_balance_total_partial")

        is_partial = d.pop("is_partial")

        key = d.pop("key")

        name = d.pop("name")

        own_balance = decimal_in(d.pop("own_balance"))

        section_key = check_board_folder_section_key(d.pop("section_key"))

        def _parse_account_ids(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                account_ids_type_0 = cast(list[str], data)

                return account_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        account_ids = _parse_account_ids(d.pop("account_ids", UNSET))

        def _parse_balance_total(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        balance_total = decimal_in(_parse_balance_total(d.pop("balance_total", UNSET)))

        def _parse_credit(data: object) -> FolderCredit | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                credit_type_0 = FolderCredit.from_dict(data)

                return credit_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(FolderCredit | None | Unset, data)

        credit = _parse_credit(d.pop("credit", UNSET))

        def _parse_own_folder_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        own_folder_id = _parse_own_folder_id(d.pop("own_folder_id", UNSET))

        def _parse_total(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        total = decimal_in(_parse_total(d.pop("total", UNSET)))

        board_folder = cls(
            is_balance_total_partial=is_balance_total_partial,
            is_partial=is_partial,
            key=key,
            name=name,
            own_balance=own_balance,
            section_key=section_key,
            account_ids=account_ids,
            balance_total=balance_total,
            credit=credit,
            own_folder_id=own_folder_id,
            total=total,
        )

        board_folder.additional_properties = d
        return board_folder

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
