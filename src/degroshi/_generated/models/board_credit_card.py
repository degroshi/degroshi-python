from __future__ import annotations

from decimal import Decimal
from ..._decimal import decimal_in, decimal_out

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset


T = TypeVar("T", bound="BoardCreditCard")


@_attrs_define
class BoardCreditCard:
    """
    Attributes:
        account_id (str):
        debt (Decimal): Decimal number encoded as a string (for example "1234.5600"); never a JSON number.
        limit (Decimal): Decimal number encoded as a string (for example "1234.5600"); never a JSON number.
        used_percent (Decimal): The card's debt over its limit, a whole percent rounded once (past 100 over the limit).
    """

    account_id: str
    debt: Decimal
    limit: Decimal
    used_percent: Decimal
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_id = self.account_id

        debt = decimal_out(self.debt)

        limit = decimal_out(self.limit)

        used_percent = decimal_out(self.used_percent)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "account_id": account_id,
                "debt": debt,
                "limit": limit,
                "used_percent": used_percent,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        account_id = d.pop("account_id")

        debt = decimal_in(d.pop("debt"))

        limit = decimal_in(d.pop("limit"))

        used_percent = decimal_in(d.pop("used_percent"))

        board_credit_card = cls(
            account_id=account_id,
            debt=debt,
            limit=limit,
            used_percent=used_percent,
        )

        board_credit_card.additional_properties = d
        return board_credit_card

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
