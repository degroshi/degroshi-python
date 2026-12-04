from __future__ import annotations

from decimal import Decimal
from ..._decimal import decimal_in, decimal_out

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset


T = TypeVar("T", bound="BoardAssetPart")


@_attrs_define
class BoardAssetPart:
    """
    Attributes:
        account_id (str):
        amount (Decimal): What the account counts for in the display currency (a pooled account's part), rounded once.
        own_amount (Decimal): The same money in the account's own currency, `own_currency` (the row's caption).
        own_currency (str):
        share_percent (Decimal): The account's part of all the money on the accounts (total_assets), a whole percent rounded
            once.
    """

    account_id: str
    amount: Decimal
    own_amount: Decimal
    own_currency: str
    share_percent: Decimal
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_id = self.account_id

        amount = decimal_out(self.amount)

        own_amount = decimal_out(self.own_amount)

        own_currency = self.own_currency

        share_percent = decimal_out(self.share_percent)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "account_id": account_id,
                "amount": amount,
                "own_amount": own_amount,
                "own_currency": own_currency,
                "share_percent": share_percent,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        account_id = d.pop("account_id")

        amount = decimal_in(d.pop("amount"))

        own_amount = decimal_in(d.pop("own_amount"))

        own_currency = d.pop("own_currency")

        share_percent = decimal_in(d.pop("share_percent"))

        board_asset_part = cls(
            account_id=account_id,
            amount=amount,
            own_amount=own_amount,
            own_currency=own_currency,
            share_percent=share_percent,
        )

        board_asset_part.additional_properties = d
        return board_asset_part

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
