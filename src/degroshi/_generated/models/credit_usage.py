from __future__ import annotations

from decimal import Decimal
from ..._decimal import decimal_in, decimal_out

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast


T = TypeVar("T", bound="CreditUsage")


@_attrs_define
class CreditUsage:
    """
    Attributes:
        available (Decimal): The limit plus the balance (own money on the card adds to it); below zero past the limit.
        debt (Decimal): The credit used: the balance below zero, else 0.
        limit (Decimal): Decimal number encoded as a string (for example "1234.5600"); never a JSON number.
        used_percent (Decimal): The debt over the limit, two places, at most 100: the bar's width.
        over_limit (None | Decimal | Unset): How far the debt is past the limit (−available), sent only then: the tile leads
            with the debt.
    """

    available: Decimal
    debt: Decimal
    limit: Decimal
    used_percent: Decimal
    over_limit: None | Decimal | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        available = decimal_out(self.available)

        debt = decimal_out(self.debt)

        limit = decimal_out(self.limit)

        used_percent = decimal_out(self.used_percent)

        over_limit: None | Decimal | Unset
        if isinstance(self.over_limit, Unset):
            over_limit = UNSET
        else:
            over_limit = decimal_out(self.over_limit)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "available": available,
                "debt": debt,
                "limit": limit,
                "used_percent": used_percent,
            }
        )
        if over_limit is not UNSET:
            field_dict["over_limit"] = over_limit

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        available = decimal_in(d.pop("available"))

        debt = decimal_in(d.pop("debt"))

        limit = decimal_in(d.pop("limit"))

        used_percent = decimal_in(d.pop("used_percent"))

        def _parse_over_limit(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        over_limit = decimal_in(_parse_over_limit(d.pop("over_limit", UNSET)))

        credit_usage = cls(
            available=available,
            debt=debt,
            limit=limit,
            used_percent=used_percent,
            over_limit=over_limit,
        )

        credit_usage.additional_properties = d
        return credit_usage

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
